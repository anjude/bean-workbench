#!/usr/bin/env python3
"""读取工作台命令清单并识别已发送的消息。"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILLS = HERE.parent / 'skills'
INDEX = HERE / 'index.yaml'
NAME = re.compile(r'#[a-z][a-z0-9-]*\Z')


def digest(value):
    data = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'))
    return hashlib.sha256(data.encode()).hexdigest()


def validate(entries, skills):
    if not isinstance(entries, list):
        raise ValueError('命令清单必须是列表')
    names = set()
    for e in entries:
        if not isinstance(e, dict) or any(not isinstance(e.get(k), str) or not e[k].strip()
                                          for k in ('name', 'usage', 'description', 'example', 'handler')):
            raise ValueError('命令条目缺少名称、用法、说明、示例或处理方式')
        name = e['name']
        if name != '#' and not NAME.fullmatch(name):
            raise ValueError('命令名称格式错误：' + name)
        if name in names:
            raise ValueError('命令重复：' + name)
        names.add(name)
        handler = e['handler']
        if handler not in ('menu', 'draft', 'skill'):
            raise ValueError('未知处理方式：' + handler)
        if (handler == 'menu' and name != '#') or (handler == 'draft' and name != '#command'):
            raise ValueError('内置处理方式与命令不匹配：' + name)
        if handler == 'skill':
            skill, action = e.get('skill', ''), e.get('action', '')
            if not isinstance(skill, str) or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', skill):
                raise ValueError('Skill 名称错误：' + name)
            path = skills / skill / 'SKILL.md'
            if not path.is_file():
                raise ValueError('Skill 不存在：' + skill)
            match = re.search(r'^  command-actions:\s*(.+)$', path.read_text(), re.M)
            actions = [s.strip() for s in match.group(1).split(',')] if match else []
            if action not in actions:
                raise ValueError('Skill 未声明动作：' + name)
    return entries


def route(message, entries):
    by_name = {e['name']: e for e in entries}
    if message.rstrip() == '#':
        return {'handler': 'menu', 'commands': [
            {k: e[k] for k in ('usage', 'description', 'example')} for e in entries]}
    match = re.match(r'^(#[^\s]*)(?:\s+([\s\S]*))?\Z', message)
    if not match:
        return {'handler': 'none'}
    name, arg = match.group(1), (match.group(2) or '').strip()
    if name not in by_name:
        matches = [e['usage'] for e in entries if e['name'].startswith(name)] if not arg else []
        return {'handler': 'hint', 'matches': matches} if matches else {'handler': 'unknown', 'hint': '发送 # 查看菜单'}
    e = by_name[name]
    if e['handler'] == 'menu':
        return {'handler': 'usage', 'usage': e['usage']}
    # 解释命令的提问留在普通对话中。
    if arg and re.fullmatch(r'(是什[么麼]意思|是什么|怎么用|如何使用|的用法)[？?。]?', arg):
        return {'handler': 'none'}
    if name == '#done' and not re.fullmatch(r'T[1-9][0-9]*', arg):
        return {'handler': 'usage', 'usage': e['usage']}
    if name == '#enter' and not arg:
        return {'handler': 'usage', 'usage': e['usage']}
    return {**e, 'argument': arg}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('operation', choices=['route', 'validate', 'digest', 'register'])
    parser.add_argument('--index', type=Path, default=INDEX)
    parser.add_argument('--skills', type=Path, default=SKILLS)
    parser.add_argument('--confirm-sha256')
    args = parser.parse_args()
    if args.operation == 'digest':
        print(digest(json.load(sys.stdin)))
        return
    doc = json.loads(args.index.read_text())
    entries = validate(doc.get('commands'), args.skills)
    if args.operation == 'validate':
        result = {'valid': True, 'count': len(entries)}
    elif args.operation == 'route':
        result = route(sys.stdin.read(), entries)
    else:
        draft = json.load(sys.stdin)
        required = ('entry', 'purpose', 'parameters', 'steps', 'output', 'permissions', 'examples')
        if not isinstance(draft, dict) or any(not draft.get(k) for k in required):
            raise ValueError('草案缺少用途、参数、步骤、输出、权限或示例')
        if not args.confirm_sha256 or args.confirm_sha256 != digest(draft):
            raise ValueError('草案未确认或已变化，请重新确认当前草案')
        updated = validate([*entries, draft['entry']], args.skills)
        doc['commands'] = updated
        args.index.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + '\n')
        result = {'registered': draft['entry']['name']}
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, TypeError, KeyError) as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(1)
