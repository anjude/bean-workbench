"""本机自媒体工作台服务。只绑定回环地址，并将主题文件作为唯一内容源。"""

from __future__ import annotations

import argparse
import base64
import html as html_lib
import json
import mimetypes
import os
import re
import subprocess
import sys
import tempfile
import threading
import time
import webbrowser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parents[3]
APP_DIR = Path(__file__).resolve().parent
TOPICS = ROOT / "task" / "beannote" / "topics"
FORMATTER = ROOT / ".agents/skills/bn-tools-format-flow/scripts/formatter.py"
BACKEND_AUTH = ROOT / ".agents/skills/tools-backend-auth/scripts/with_auth.go"
BACKEND_DIR = ROOT / "business-repo/backend-superone"
IDENTITY_TOKEN = ROOT / ".agents/local-config/image-upload/admin.jwt"
PLATFORM_FILES = {
    "wechat": ("发布稿_公众号.md", "发布稿.md"),
    "xhs": ("发布稿_小红书.md",),
}
DRAFT_LOCK = threading.Lock()


def topic_path(slug: str) -> Path:
    if not slug or Path(slug).name != slug or slug.startswith("."):
        raise ValueError("主题目录名称无效")
    path = TOPICS / slug
    if not path.is_dir() or path.resolve().parent != TOPICS.resolve():
        raise FileNotFoundError("主题不存在")
    return path


def draft_file(topic: Path, platform: str, create: bool = False) -> Path | None:
    if platform not in PLATFORM_FILES:
        raise ValueError("平台类型无效")
    for filename in PLATFORM_FILES[platform]:
        candidate = topic / filename
        if candidate.is_file():
            return candidate
    if create:
        return topic / PLATFORM_FILES[platform][0]
    return None


def draft_title(text: str) -> str:
    for line in text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return ""


def topic_info(topic: Path) -> dict:
    readme = topic / "README.md"
    result = {"slug": topic.name, "name": topic.name.split("_", 1)[-1], "readme": readme.read_text(encoding="utf-8") if readme.exists() else ""}
    for platform in PLATFORM_FILES:
        path = draft_file(topic, platform)
        text = path.read_text(encoding="utf-8") if path else ""
        result[platform] = {"filename": path.name if path else PLATFORM_FILES[platform][0], "content": text, "exists": bool(path), "title": draft_title(text)}
    result["covers"] = [p.name for p in topic.iterdir() if p.is_file() and p.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}]
    return result


class Handler(SimpleHTTPRequestHandler):
    server_version = "MediaWorkbench/0.1"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(APP_DIR / "web"), **kwargs)

    def log_message(self, fmt, *args):
        # 不把接口 payload、凭证或内容写入终端日志。
        print(f"[{self.log_date_time_string()}] {self.address_string()} {args[0] if args else ''}")

    def send_json(self, status: int, payload: dict):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def body_json(self) -> dict:
        size = int(self.headers.get("Content-Length", "0"))
        if size > 16 * 1024 * 1024:
            raise ValueError("请求内容超过 16 MB")
        return json.loads(self.rfile.read(size).decode("utf-8"))

    def trusted_api_request(self) -> bool:
        port = self.server.server_port
        allowed_hosts = {f"127.0.0.1:{port}", f"localhost:{port}"}
        host = self.headers.get("Host", "").lower()
        origin = self.headers.get("Origin")
        allowed_origins = {f"http://127.0.0.1:{port}", f"http://localhost:{port}"}
        if host not in allowed_hosts or (origin and origin.rstrip("/") not in allowed_origins):
            self.send_json(403, {"error": "仅允许本机工作台页面调用此接口"})
            return False
        if not self.headers.get("Content-Type", "").lower().startswith("application/json"):
            self.send_json(415, {"error": "接口只接受 JSON 请求"})
            return False
        return True

    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == "/api/topics":
            topics = [topic_info(path) for path in sorted(TOPICS.iterdir(), reverse=True) if path.is_dir() and not path.name.startswith(".")]
            return self.send_json(200, {"topics": topics})
        if parsed.path.startswith("/api/topic/"):
            try:
                slug = unquote(parsed.path.removeprefix("/api/topic/"))
                return self.send_json(200, topic_info(topic_path(slug)))
            except (ValueError, FileNotFoundError) as exc:
                return self.send_json(404, {"error": str(exc)})
        if parsed.path.startswith("/topic-file/"):
            try:
                rest = parsed.path.removeprefix("/topic-file/").split("/", 1)
                topic = topic_path(unquote(rest[0]))
                filepath = (topic / unquote(rest[1])).resolve()
                if topic.resolve() not in filepath.parents or not filepath.is_file():
                    raise FileNotFoundError()
                data = filepath.read_bytes()
                self.send_response(200)
                self.send_header("Content-Type", mimetypes.guess_type(filepath.name)[0] or "application/octet-stream")
                self.send_header("Content-Length", str(len(data)))
                self.send_header("Cache-Control", "no-store")
                self.end_headers()
                return self.wfile.write(data)
            except (ValueError, FileNotFoundError, IndexError):
                return self.send_json(404, {"error": "文件不存在"})
        return super().do_GET()

    def do_POST(self):
        if not self.trusted_api_request():
            return
        parsed = urlparse(self.path)
        try:
            data = self.body_json()
            if parsed.path == "/api/topics":
                return self.create_topic(data)
            if parsed.path == "/api/preview/wechat":
                return self.wechat_preview(data)
            if parsed.path == "/api/cards/export":
                return self.export_cards(data)
            if parsed.path == "/api/wechat/draft":
                return self.create_wechat_draft(data)
            return self.send_json(404, {"error": "接口不存在"})
        except (ValueError, OSError, subprocess.TimeoutExpired) as exc:
            return self.send_json(400, {"error": str(exc)[:400]})

    def do_PUT(self):
        if not self.trusted_api_request():
            return
        try:
            data = self.body_json()
            topic = topic_path(data.get("slug", ""))
            platform = data.get("platform")
            if platform not in PLATFORM_FILES:
                return self.send_json(400, {"error": "平台类型无效"})
            path = draft_file(topic, platform, create=True)
            content = data.get("content")
            if not isinstance(content, str) or not content.strip():
                return self.send_json(400, {"error": "稿件内容不能为空"})
            path.write_text(content.rstrip() + "\n", encoding="utf-8")
            return self.send_json(200, {"ok": True, "filename": path.name, "saved_at": time.strftime("%Y-%m-%d %H:%M:%S")})
        except (ValueError, OSError) as exc:
            return self.send_json(400, {"error": str(exc)})

    def create_topic(self, data: dict):
        name = re.sub(r"[\\/:*?\"<>|\r\n]", " ", str(data.get("name", ""))).strip()
        if not name or len(name) > 80:
            return self.send_json(400, {"error": "请输入 1 到 80 个字符的主题名称"})
        day = time.strftime("%y%m%d")
        year, month, date = int(day[:2]), int(day[2:4]), int(day[4:])
        digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        code = digits[(year % 36)] + digits[month] + digits[date]
        existing = [p.name for p in TOPICS.iterdir() if p.is_dir() and p.name.startswith(code)]
        serial = 1
        for item in existing:
            m = re.match(rf"{code}([0-9A-Z])_", item)
            if m:
                serial = max(serial, digits.index(m.group(1)) + 1)
        if serial >= 36:
            return self.send_json(409, {"error": "今日主题编号已用完"})
        slug = f"{code}{digits[serial]}_{name}"
        target = TOPICS / slug
        target.mkdir()
        (target / "README.md").write_text(f"# {name}\n\n> 状态：创作中\n\n## 主题\n\n{name}\n\n## 进度\n\n- 已创建主题目录\n- 待完善稿件\n", encoding="utf-8")
        (target / "发布稿_公众号.md").write_text(f"# {name}\n\n", encoding="utf-8")
        (target / "发布稿_小红书.md").write_text(f"# {name}\n\n", encoding="utf-8")
        return self.send_json(201, topic_info(target))

    def wechat_preview(self, data: dict):
        topic = topic_path(data.get("slug", ""))
        path = draft_file(topic, "wechat")
        if not path:
            return self.send_json(400, {"error": "请先保存公众号稿件"})
        out = topic / "publish" / "media-workbench"
        out.mkdir(parents=True, exist_ok=True)
        title = draft_title(path.read_text(encoding="utf-8"))
        result = subprocess.run([sys.executable, str(FORMATTER), str(path), "--title", title, "--output-dir", str(out)], cwd=ROOT, capture_output=True, text=True, timeout=120)
        if result.returncode:
            return self.send_json(400, {"error": (result.stderr or result.stdout)[-800:]})
        preview = out / "preview.html"
        return self.send_json(200, {"ok": True, "url": f"/topic-file/{topic.name}/publish/media-workbench/preview.html", "path": str(preview)})

    def export_cards(self, data: dict):
        topic = topic_path(data.get("slug", ""))
        cards = data.get("cards")
        if not isinstance(cards, list) or not cards or len(cards) > 30:
            return self.send_json(400, {"error": "卡片数量无效"})
        out = topic / "publish" / "xhs-cards"
        out.mkdir(parents=True, exist_ok=True)
        saved = []
        for index, item in enumerate(cards, 1):
            encoded = str(item).split(",", 1)[-1]
            raw = base64.b64decode(encoded, validate=True)
            if len(raw) > 8 * 1024 * 1024 or not raw.startswith(b"\x89PNG\r\n\x1a\n"):
                return self.send_json(400, {"error": f"第 {index} 张卡片不是有效 PNG 或超过 8 MB"})
            path = out / f"card-{index:02d}.png"
            path.write_bytes(raw)
            saved.append(path.name)
        return self.send_json(200, {"ok": True, "files": saved, "path": str(out)})

    def backend_request(self, api_path: str, *, upload: Path | None = None, payload: dict | None = None) -> dict:
        command = [
            "go", "run", str(BACKEND_AUTH), "-env", "live", "-admin",
            "-identity-token-file", str(IDENTITY_TOKEN), "-method", "POST", "-path", api_path,
        ]
        with tempfile.TemporaryDirectory(prefix="media-workbench-") as temp_dir:
            os.chmod(temp_dir, 0o700)
            if upload is not None:
                command.extend(["-upload-file", str(upload)])
            elif payload is not None:
                body_file = Path(temp_dir) / "request.json"
                body_file.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
                os.chmod(body_file, 0o600)
                command.extend(["-body-file", str(body_file)])
            else:
                raise ValueError("后端请求缺少文件或 JSON 内容")
            result = subprocess.run(command, cwd=BACKEND_DIR, capture_output=True, text=True, timeout=120)
        try:
            envelope = json.loads(result.stdout)
        except json.JSONDecodeError:
            detail = (result.stderr or "Superone 后端没有返回可读结果")[-500:]
            raise ValueError(detail) from None
        response = envelope.get("response") if isinstance(envelope, dict) else None
        if result.returncode or not isinstance(response, dict):
            detail = response.get("msg") or response.get("detail") if isinstance(response, dict) else None
            detail = detail or (result.stderr or "Superone 后端请求失败")[-500:]
            raise ValueError(str(detail))
        if response.get("err_code", 0) != 0:
            raise ValueError(str(response.get("msg") or response.get("detail") or "Superone 后端返回业务错误"))
        data = response.get("data", response)
        if not isinstance(data, dict):
            raise ValueError("Superone 后端返回数据格式无效")
        return data

    def create_wechat_draft(self, data: dict):
        if not DRAFT_LOCK.acquire(blocking=False):
            return self.send_json(409, {"error": "已有公众号草稿提交正在处理，请等待当前结果"})
        try:
            return self._create_wechat_draft(data)
        finally:
            DRAFT_LOCK.release()

    def _create_wechat_draft(self, data: dict):
        topic = topic_path(data.get("slug", ""))
        title = str(data.get("title", "")).strip()
        digest = str(data.get("digest", "")).strip()
        cover_data = str(data.get("cover", ""))
        html = topic / "publish" / "media-workbench" / "article_wechat.html"
        if not html.is_file():
            return self.send_json(400, {"error": "请先生成公众号排版预览"})
        if not title or not digest or not cover_data:
            return self.send_json(400, {"error": "标题、摘要和封面都需要填写"})
        if len(title) > 32:
            return self.send_json(400, {"error": "公众号标题不能超过 32 个字符"})
        image = base64.b64decode(cover_data.split(",", 1)[-1], validate=True)
        if len(image) > 1024 * 1024 or not image.startswith((b"\xff\xd8\xff", b"\x89PNG\r\n\x1a\n")):
            return self.send_json(400, {"error": "封面需为不超过 1 MB 的 JPG 或 PNG"})
        publish = topic / "publish"
        publish.mkdir(exist_ok=True)
        prior_receipts = sorted(publish.glob("media-workbench-draft-*.json"), reverse=True)
        for prior in prior_receipts:
            try:
                prior_state = json.loads(prior.read_text(encoding="utf-8")).get("state")
            except (OSError, json.JSONDecodeError):
                return self.send_json(409, {"error": f"发现无法读取的草稿回执：{prior.name}；请先核对回执和公众号后台"})
            if prior_state == "pending":
                return self.send_json(409, {"error": f"已有待核草稿回执 {prior.name}；请先核对公众号后台，不能重复提交"})
            if prior_state == "accepted":
                return self.send_json(409, {"error": f"本主题已有草稿回执 {prior.name}；首版不重复新建，请先核对并在现有发布工具中维护该草稿"})
        source_html = html.read_text(encoding="utf-8")
        if len(source_html) > 20000 or len(source_html.encode("utf-8")) > 1024 * 1024:
            return self.send_json(400, {"error": "公众号正文需少于等于 20,000 字符且不超过 1 MB"})
        image_pattern = re.compile(r'(<img\b[^>]*\bsrc=)(["\'])(.*?)(\2)', re.IGNORECASE | re.DOTALL)
        images = []
        for match in image_pattern.finditer(source_html):
            src = html_lib.unescape(match.group(3))
            if src.startswith("https://mmbiz.qpic.cn/"):
                continue
            if src.startswith(("https://", "http://", "data:")):
                return self.send_json(400, {"error": "公众号正文图片需要本机主题图片或微信图片 URL"})
            image_path = (topic / src).resolve()
            if topic.resolve() not in image_path.parents or not image_path.is_file():
                return self.send_json(400, {"error": f"正文图片不存在或路径不在主题内：{src}"})
            images.append((match.group(0), image_path))
        # 先完成本地素材路径校验，再通过图片 URL 能力上传并回填微信图床地址。
        replacements = {}
        for original, image_path in images:
            if original in replacements:
                continue
            if image_path.stat().st_size > 4 * 1024 * 1024:
                return self.send_json(400, {"error": f"正文图片超过 Superone 上传接口的 4 MiB 上限：{image_path.name}"})
            uploaded_image = self.backend_request("/api/so/common/wx_upload", upload=image_path)
            image_url = uploaded_image.get("url")
            if not isinstance(image_url, str) or not image_url.startswith("https://"):
                return self.send_json(502, {"error": "正文图片上传未返回 HTTPS 图片 URL"})
            replacements[original] = image_url

        def replace_image(match):
            replacement = replacements.get(match.group(0))
            if not replacement:
                return match.group(0)
            return match.group(1) + match.group(2) + html_lib.escape(replacement, quote=True) + match.group(4)

        if replacements:
            source_html = image_pattern.sub(replace_image, source_html)
            if len(source_html) > 20000 or len(source_html.encode("utf-8")) > 1024 * 1024:
                return self.send_json(400, {"error": "图片 URL 回填后正文超过公众号接口大小限制"})
            html.write_text(source_html, encoding="utf-8")
        ext = ".png" if image.startswith(b"\x89PNG") else ".jpg"
        cover = publish / f"media-workbench-cover{ext}"
        cover.write_bytes(image)
        uploaded = self.backend_request("/api/so/wechat/material/image", upload=cover)
        media_id = uploaded.get("media_id")
        if not media_id:
            return self.send_json(502, {"error": "Superone 后端未返回封面素材 ID"})
        stamp = time.strftime("%Y%m%d-%H%M%S")
        receipt = publish / f"media-workbench-draft-{stamp}.json"
        receipt_data = {"state": "pending", "created_at": time.strftime("%Y-%m-%d %H:%M:%S"), "title": title, "cover_media_id": media_id}
        try:
            with receipt.open("x", encoding="utf-8") as receipt_file:
                json.dump(receipt_data, receipt_file, ensure_ascii=False, indent=2)
                receipt_file.write("\n")
                receipt_file.flush()
                os.fsync(receipt_file.fileno())
        except FileExistsError:
            return self.send_json(409, {"error": "草稿回执文件名冲突；请稍后重试并先核对草稿箱"})
        payload = {
            "title": title,
            "author": "豆小匠",
            "digest": digest,
            "content": source_html,
            "thumb_media_id": media_id,
            "need_open_comment": 1,
            "only_fans_can_comment": 0,
            "auto_upload_images": False,
        }
        try:
            response = self.backend_request("/api/so/wechat/article/draft", payload=payload)
        except (ValueError, subprocess.TimeoutExpired) as exc:
            return self.send_json(504, {"ok": False, "status": "结果待核", "receipt": str(receipt), "error": f"草稿请求未确认成功：{str(exc)[:350]}；请先核对回执与公众号后台，不要重复提交"})
        draft_id = response.get("media_id")
        if not draft_id:
            return self.send_json(504, {"ok": False, "status": "结果待核", "receipt": str(receipt), "error": "后端响应未包含草稿 ID；请先核对公众号后台，不要重复提交"})
        receipt_data.update({"state": "accepted", "media_id": draft_id, "accepted_at": time.strftime("%Y-%m-%d %H:%M:%S")})
        receipt.write_text(json.dumps(receipt_data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return self.send_json(200, {"ok": True, "status": "已受理", "receipt": str(receipt), "media_id": draft_id})


def main():
    parser = argparse.ArgumentParser(description="启动本机自媒体工作台")
    parser.add_argument("--port", type=int, default=8766)
    parser.add_argument("--no-browser", action="store_true")
    args = parser.parse_args()
    server = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    url = f"http://127.0.0.1:{args.port}"
    print(f"自媒体工作台已启动：{url}（仅本机可访问，按 Ctrl+C 停止）")
    if not args.no_browser:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n工作台已停止")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
