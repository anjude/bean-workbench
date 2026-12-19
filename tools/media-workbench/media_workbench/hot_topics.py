"""从知微舆论场读取供个人查看的公开热榜。"""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
import json
from urllib.parse import urlencode, urlparse
from urllib.request import Request, urlopen

PLATFORMS = (("weibo", "微博"), ("bilibili", "B 站"), ("little-red-book", "小红书"))
ENDPOINT = "https://trends.zhiweidata.com/hotSearchTrend/search/longTimeInListSearch"


def fetch_platform(platform):
    platform_id, name = platform
    result = {"id": platform_id, "name": name, "status": "error", "fetched_at": None, "items": [], "error": "获取失败，请稍后重试"}
    try:
        url = ENDPOINT + "?" + urlencode({"type": platform_id, "sortType": "realTime"})
        request = Request(url, headers={"User-Agent": "Mozilla/5.0", "Referer": "https://trends.zhiweidata.com/"})
        with urlopen(request, timeout=10) as response:
            payload = json.load(response)
        if not payload.get("state") or not isinstance(payload.get("data"), list):
            return result
        items = []
        for entry in payload["data"][:20]:
            if not isinstance(entry, dict) or not entry.get("name"):
                continue
            link = entry.get("url") or ""
            if not isinstance(link, str) or urlparse(link).scheme not in ("http", "https"):
                link = ""
            items.append({"title": str(entry["name"]), "rank": entry.get("rank"), "url": link})
        result.update(status="ok" if items else "empty", fetched_at=datetime.now().astimezone().isoformat(), items=items, error="")
    except (OSError, ValueError, TypeError, AttributeError):
        pass
    return result


def refresh():
    with ThreadPoolExecutor(max_workers=len(PLATFORMS)) as pool:
        return {"platforms": list(pool.map(fetch_platform, PLATFORMS))}
