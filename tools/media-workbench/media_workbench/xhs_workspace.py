#!/usr/bin/env python3
"""小红书逐页工作区：由本机服务使用模型环境 Python 调用。"""
import base64
import importlib.util
import json
import os
import re
import sys
import tempfile
import time
import zipfile
from io import BytesIO
from pathlib import Path
from urllib.parse import quote

from PIL import Image

ROOT = Path(__file__).resolve().parents[3]
TOPICS = ROOT / 'task/beannote/topics'
WORKFLOW = ROOT / '.agents/skills/bn-tools-format-flow/scripts/xhs_workflow.py'
spec = importlib.util.spec_from_file_location('xhs_workflow', WORKFLOW)
workflow = importlib.util.module_from_spec(spec)
spec.loader.exec_module(workflow)


def topic_path(slug):
    if not isinstance(slug, str) or not slug or Path(slug).name != slug or slug.startswith('.'):
        raise ValueError('主题无效')
    topic = (TOPICS / slug).resolve()
    if topic.parent != TOPICS.resolve() or not topic.is_dir():
        raise ValueError('主题不存在')
    return topic


def inside(topic, path, required=True):
    f = (topic / path).resolve()
    if topic not in f.parents or (required and not f.is_file()):
        raise ValueError('素材不存在或不属于当前主题')
    return f


def url(slug, relative):
    return '/topic-file/' + quote(slug, safe='') + '/' + quote(relative, safe='/')


def state_file(topic):
    return topic / 'source/小红书图文-工作区.json'


def save_state(topic, data):
    path = state_file(topic)
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', dir=path.parent, delete=False) as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write('\n')
        tmp = f.name
    os.replace(tmp, path)


def load_state(topic):
    path = state_file(topic)
    if not path.is_file():
        raise ValueError('请先建立逐页图文工作区')
    return json.loads(path.read_text(encoding='utf-8'))


def view(topic, data):
    slug = topic.name
    for page in data.get('pages', []):
        preview = f"publish/xhs-editor/pages/{page['number']:02d}.png"
        page['preview_url'] = (url(slug, preview) + '?v=' + str(page.get('revision', 0))) if (topic / preview).is_file() else None
        page['image_url'] = url(slug, page['image']) if page.get('image') else None
    return data


def choices(topic):
    source = topic / 'source'
    files = list(source.glob('*.md')) if source.exists() else []
    pages = [x for x in files if re.search(r'^## 第\s*1\s*页', x.read_text(encoding='utf-8'), re.M)]
    configs = list(source.glob('*素材配置*.json')) if source.exists() else []
    pages.sort(key=lambda p: p.stat().st_mtime, reverse=True)
    configs.sort(key=lambda p: p.stat().st_mtime, reverse=True)
    assets = []
    for folder in (source, topic/'publish'):
        if folder.is_dir():
            for x in folder.rglob('*'):
                if x.is_file() and x.suffix.lower() in ('.png', '.jpg', '.jpeg', '.webp') and 'xhs-editor' not in x.parts:
                    assets.append(str(x.relative_to(topic)))
    return {'pages': [str(p.relative_to(topic)) for p in pages], 'configs': [str(p.relative_to(topic)) for p in configs], 'images': sorted(assets)}


def page_by_number(data, num):
    if not isinstance(num, int) or num < 1 or num > len(data['pages']):
        raise ValueError('页码无效')
    return data['pages'][num-1]


def render(topic, data, page):
    rel = page.get('image')
    image = inside(topic, rel) if rel else None
    if page.get('needs_generation') and not image:
        raise ValueError(f"第 {page['number']} 页等待生成插画")
    dest = topic / f"publish/xhs-editor/pages/{page['number']:02d}.png"
    dest.parent.mkdir(parents=True, exist_ok=True)
    temp = dest.with_name(dest.stem + '.tmp.png')
    workflow.draw_page(page, image, temp, len(data['pages']), generated=bool(page.get('illustration')))
    os.replace(temp, dest)
    page['rendered'] = True
    page['revision'] = page.get('revision', 0) + 1


def run(req):
    topic = topic_path(req.get('slug'))
    action = req.get('action')
    if action == 'get':
        result = {'choices': choices(topic), 'workspace': None}
        if state_file(topic).is_file():
            result['workspace'] = view(topic, load_state(topic))
        return result
    if action == 'init':
        if state_file(topic).exists():
            raise ValueError('工作区已存在，请直接编辑')
        if req.get('pages'):
            pfile = inside(topic, req['pages'])
            pages = workflow.parse_pages(pfile)
            cf = inside(topic, req['assets']) if req.get('assets') else None
            config = json.loads(cf.read_text(encoding='utf-8')) if cf else {}
            for page in pages:
                item = config.get(str(page['number']), {})
                image = (cf.parent / item['image']).resolve() if item.get('image') and cf else None
                if image:
                    if topic not in image.parents or not image.is_file():
                        raise ValueError(f"第 {page['number']} 页素材不存在或不属于主题")
                    page['image'] = str(image.relative_to(topic))
                else:
                    page['image'] = ''
                page['prompt'] = item.get('prompt', '')
                page['needs_generation'] = bool(page['prompt'] and not image)
                page['illustration'] = bool(item.get('illustration') or item.get('prompt'))
                page['rendered'] = False
        else:
            pages = [{'number':1, 'title':['新的一页'], 'body':[], 'art':'', 'image':'', 'prompt':'', 'needs_generation':False, 'illustration':False, 'rendered':False}]
        data = {'pages':pages, 'source_pages':req.get('pages',''), 'source_assets':req.get('assets','')}
        for page in pages:
            if not page.get('needs_generation'):
                render(topic, data, page)
        save_state(topic, data)
        return {'workspace':view(topic,data)}
    data = load_state(topic)
    if action == 'save':
        incoming = req['page']; page = page_by_number(data, incoming.get('number'))
        title = incoming.get('title', [])
        body = incoming.get('body', [])
        if not isinstance(title, list) or not title or not all(isinstance(x,str) for x in title) or not all(isinstance(x,str) for x in body):
            raise ValueError('请填写标题和正文')
        image = incoming.get('image','')
        if image: inside(topic, image)
        prompt = str(incoming.get('prompt',''))
        page.update(title=title,body=body,art=str(incoming.get('art','')),prompt=prompt,image=image,illustration=bool(incoming.get('illustration')),rendered=False,needs_generation=bool(prompt and not image))
        save_state(topic,data)
        return {'workspace':view(topic,data)}
    if action == 'add':
        n=len(data['pages'])+1
        data['pages'].append({'number':n,'title':['新的一页'],'body':[],'art':'','image':'','prompt':'','needs_generation':False,'illustration':False,'rendered':False})
        save_state(topic,data);return {'workspace':view(topic,data)}
    if action == 'render':
        page=page_by_number(data,req.get('number'));render(topic,data,page);save_state(topic,data);return {'workspace':view(topic,data)}
    if action == 'upload':
        page=page_by_number(data,req.get('number'))
        raw=base64.b64decode(req.get('image','').split(',',1)[-1],validate=True)
        if len(raw)>8*1024*1024: raise ValueError('图片不能超过 8 MB')
        im=Image.open(BytesIO(raw)); im.verify()
        ext={'PNG':'.png','JPEG':'.jpg','WEBP':'.webp'}.get(im.format)
        if not ext: raise ValueError('请选择 PNG、JPG 或 WebP 图片')
        rel=f"publish/xhs-editor/assets/upload-{page['number']:02d}-{time.time_ns()}{ext}"
        f=topic/rel;f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(raw)
        page.update(image=rel,illustration=False,rendered=False,needs_generation=False);save_state(topic,data);return {'workspace':view(topic,data)}
    if action == 'generated':
        page=page_by_number(data,req.get('number')); path=inside(topic,req['image'])
        page.update(image=str(path.relative_to(topic)),illustration=True,rendered=False,needs_generation=False,prompt=req.get('prompt',''))
        render(topic,data,page);save_state(topic,data);return {'workspace':view(topic,data)}
    if action == 'export':
        for page in data['pages']:
            if not page.get('rendered') or not (topic/f"publish/xhs-editor/pages/{page['number']:02d}.png").is_file():
                raise ValueError(f"第 {page['number']} 页尚未排版或已修改，请先重新排版")
        out=topic/'publish/xhs-editor';out.mkdir(parents=True,exist_ok=True)
        temp=out/'图文包.tmp.zip'; target=out/'小红书图文包.zip'
        with zipfile.ZipFile(temp,'w',zipfile.ZIP_DEFLATED) as z:
            for page in data['pages']:
                f=out/f"pages/{page['number']:02d}.png";z.write(f,f"图片/{page['number']:02d}.png")
            for name in ('发布稿_小红书.md','置顶留言_小红书.md'):
                f=topic/name
                if f.is_file():z.write(f,name)
        os.replace(temp,target)
        return {'url':url(topic.name,str(target.relative_to(topic))), 'count':len(data['pages'])}
    raise ValueError('操作无效')


if __name__ == '__main__':
    try:
        print(json.dumps(run(json.load(sys.stdin)), ensure_ascii=False))
    except Exception as exc:
        print(json.dumps({'error':str(exc)},ensure_ascii=False))
        sys.exit(1)
