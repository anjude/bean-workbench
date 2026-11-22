"""下载 yt-dlp 可访问的公开单个视频文件。"""

from pathlib import Path

from . import generic_video


def download_video_file(source_url, destination_dir):
    generic_video.parse_video_input(source_url)
    try:
        from yt_dlp.utils import DownloadError
    except ImportError:
        DownloadError = ()
    destination = Path(destination_dir).expanduser().resolve()
    destination.mkdir(parents=True, exist_ok=True)
    output_template = str(destination / "%(title).160B-%(id)s.%(ext)s")

    options = {
        "format": "bv*[height<=1080]+ba/b[height<=1080]",
        "merge_output_format": "mp4",
        "outtmpl": output_template,
    }
    try:
        with generic_video._ydl(**options) as ydl:
            info = ydl.extract_info(source_url, download=False)
            if not info or not info.get("formats"):
                raise ValueError("下载器没有找到可访问的视频流")
            if info.get("_type") not in (None, "video"):
                raise ValueError("请提供单个视频链接，不支持播放列表")
            if info.get("is_live") or info.get("live_status") in ("is_live", "is_upcoming", "post_live"):
                raise ValueError("暂不下载直播或直播回放处理中的视频")
            if info.get("availability") in ("private", "premium_only", "subscriber_only", "needs_auth"):
                raise ValueError("视频存在访问限制，当前会话无法下载")
            downloaded = ydl.process_ie_result(info, download=True)
    except DownloadError as exc:
        raise RuntimeError(str(exc)) from exc

    video_id = downloaded.get("id") or info.get("id")
    video_suffixes = {".mp4", ".m4v", ".mov", ".mkv", ".webm", ".avi"}
    candidates = [
        path for path in destination.glob("*-" + str(video_id) + ".*")
        if path.is_file() and path.suffix.lower() in video_suffixes
    ]
    if not candidates:
        raise RuntimeError("yt-dlp 已结束，但没有找到下载后的视频文件")
    candidates.sort(key=lambda path: (path.suffix.lower() == ".mp4", path.stat().st_mtime), reverse=True)
    output = candidates[0]
    return {
        "title": downloaded.get("title") or info.get("title") or str(video_id),
        "url": downloaded.get("webpage_url") or info.get("webpage_url") or source_url,
        "path": str(output),
    }
