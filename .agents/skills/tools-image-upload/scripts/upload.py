#!/usr/bin/env python3
"""通过后端上传本地图片，输出服务返回的 HTTPS URL。"""
import argparse
import json
import pathlib
import subprocess
import sys
import tempfile
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parents[4]
BACKEND = ROOT / 'business-repo/backend-superone'
HELPER = ROOT / '.agents/skills/tools-backend-auth/scripts/with_auth.go'
DEFAULT_OPENID = ROOT / '.agents/local-config/backend-superone/live-admin-openid'


def image_type(data):
    if data.startswith(b'\x89PNG\r\n\x1a\n'):
        return '.png'
    if data.startswith(b'\xff\xd8\xff'):
        return '.jpg'
    if data.startswith((b'GIF87a', b'GIF89a')):
        return '.gif'
    if len(data) >= 12 and data[:4] == b'RIFF' and data[8:12] == b'WEBP':
        return '.webp'
    raise ValueError('仅支持 PNG、JPEG、GIF、WebP 图片')


def main():
    parser = argparse.ArgumentParser(description='调用后端图片上传接口，输出 JSON 回执')
    parser.add_argument('image', type=pathlib.Path, help='待上传的本地图片路径')
    parser.add_argument('--env', choices=('test', 'live'), required=True, help='明确选择 test 或 live')
    identity = parser.add_mutually_exclusive_group()
    identity.add_argument('--openid-file', type=pathlib.Path, default=None, help='权限受限的身份文件')
    identity.add_argument('--token-file', type=pathlib.Path, help='有效的身份 JWT 文件，由鉴权工具验签')
    args = parser.parse_args()
    try:
        with args.image.open('rb') as f:
            data = f.read(4 * 1024 * 1024 + 1)
        if not data or len(data) > 4 * 1024 * 1024:
            raise ValueError('图片大小须在 1 字节至 4 MiB 之间')
        extension = image_type(data)
        # 使用安全文件名，避免后端用上传名构造临时路径时受到原文件名影响。
        with tempfile.TemporaryDirectory(prefix='image-upload-') as folder:
            upload = pathlib.Path(folder) / ('image' + extension)
            upload.write_bytes(data)
            identity_args = (['-identity-token-file', str(args.token_file.resolve())] if args.token_file
                             else ['-openid-file', str((args.openid_file or DEFAULT_OPENID).resolve())])
            cmd = ['go', 'run', str(HELPER), '-env', args.env, *identity_args,
                   '-method', 'POST', '-path', '/api/so/common/wx_upload', '-upload-file', str(upload)]
            proc = subprocess.run(cmd, cwd=BACKEND, capture_output=True, text=True, timeout=120)
        try:
            result = json.loads(proc.stdout)
        except json.JSONDecodeError:
            raise ValueError('鉴权或上传请求失败，请检查本机配置和网络') from None
        response = result.get('response')
        if proc.returncode != 0 or not isinstance(response, dict) or response.get('err_code') != 0:
            code = response.get('err_code', '未知') if isinstance(response, dict) else '未知'
            raise ValueError('后端上传失败，HTTP 状态：%s，业务码：%s' % (result.get('http_status', '未知'), code))
        data = response.get('data')
        url = data.get('url') if isinstance(data, dict) else None
        parsed = urllib.parse.urlsplit(url) if isinstance(url, str) else None
        if not parsed or parsed.scheme != 'https' or not parsed.hostname:
            raise ValueError('后端未返回有效的 HTTPS 图片地址')
        print(json.dumps({'environment': args.env, 'url': url}, ensure_ascii=False))
    except (ValueError, OSError, subprocess.TimeoutExpired) as exc:
        print(f'上传失败：{exc}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
