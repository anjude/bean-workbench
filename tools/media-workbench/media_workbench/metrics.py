"""公众号与小红书只读指标采集、快照存储和复盘查询。"""

from __future__ import annotations

import importlib.util
import json
import os
import re
import subprocess
import threading
import time
from datetime import date, datetime, time as day_time, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TOPICS = ROOT / "task" / "beannote" / "topics"
LOCAL = ROOT / ".agents" / "local-config" / "media-workbench"
DB_PATH = LOCAL / "metrics.sqlite"
PROFILE_DIR = LOCAL / "chrome-profile"
WECHAT_PUBLISH = ROOT / ".agents" / "skills" / "bn-tools-publish-flow" / "scripts" / "publish.py"
XHS_COLLECTOR = Path(__file__).with_name("metrics_xhs.mjs")
WX_API_ROOT = "https://api.weixin.qq.com/datacube"
WX_DATA_START = date(2025, 11, 1)
TZ = timezone(timedelta(hours=8))
SYNC_LOCK = threading.Lock()


def _private_dir() -> None:
    LOCAL.mkdir(parents=True, exist_ok=True, mode=0o700)
    os.chmod(LOCAL, 0o700)


def _db():
    _private_dir()
    import sqlite3

    db = sqlite3.connect(DB_PATH, timeout=15)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys=ON")
    db.executescript(
        """
        CREATE TABLE IF NOT EXISTS metric_item (
          platform TEXT NOT NULL,
          item_id TEXT NOT NULL,
          title TEXT NOT NULL,
          url TEXT,
          published_at TEXT,
          topic_slug TEXT,
          first_seen_at TEXT NOT NULL,
          last_seen_at TEXT NOT NULL,
          PRIMARY KEY (platform, item_id)
        );
        CREATE INDEX IF NOT EXISTS metric_item_topic_idx
          ON metric_item(topic_slug, published_at);
        CREATE TABLE IF NOT EXISTS metric_snapshot (
          platform TEXT NOT NULL,
          item_id TEXT NOT NULL,
          stat_date TEXT NOT NULL,
          collected_at TEXT NOT NULL,
          views INTEGER,
          read_users INTEGER,
          share_users INTEGER,
          comments INTEGER,
          likes INTEGER,
          favorites INTEGER,
          shares INTEGER,
          extra_json TEXT NOT NULL DEFAULT '{}',
          PRIMARY KEY (platform, item_id, stat_date),
          FOREIGN KEY (platform, item_id) REFERENCES metric_item(platform, item_id)
        );
        CREATE INDEX IF NOT EXISTS metric_snapshot_date_idx
          ON metric_snapshot(stat_date, platform, item_id);
        CREATE TABLE IF NOT EXISTS metric_source_run (
          platform TEXT PRIMARY KEY,
          attempted_at TEXT,
          succeeded_at TEXT,
          state TEXT NOT NULL DEFAULT 'not_run',
          error TEXT
        );
        """
    )
    os.chmod(DB_PATH, 0o600)
    return db


def _now() -> datetime:
    return datetime.now(TZ)


def _stamp(value: datetime | None = None) -> str:
    return (value or _now()).isoformat(timespec="seconds")


def _norm_title(value: str) -> str:
    return re.sub(r"\s+", " ", value).strip().casefold()


def _draft_title(path: Path) -> str:
    try:
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.startswith("# "):
                return line[2:].strip()
    except OSError:
        pass
    return ""


def _topic_match(platform: str, title: str) -> str | None:
    key = _norm_title(title)
    if not key:
        return None
    matches = []
    for topic in TOPICS.iterdir():
        if not topic.is_dir() or topic.name.startswith("."):
            continue
        if platform == "wechat":
            file = topic / "发布稿_公众号.md"
            if not file.is_file():
                file = topic / "发布稿.md"
        else:
            file = topic / "发布稿_小红书.md"
        if file.is_file() and _norm_title(_draft_title(file)) == key:
            matches.append(topic.name)
    return matches[0] if len(matches) == 1 else None


def _save_item(db, platform: str, item_id: str, title: str, url: str | None,
               published_at: str | None, collected_at: str) -> None:
    topic_slug = _topic_match(platform, title)
    db.execute(
        """INSERT INTO metric_item
           (platform,item_id,title,url,published_at,topic_slug,first_seen_at,last_seen_at)
           VALUES (?,?,?,?,?,?,?,?)
           ON CONFLICT(platform,item_id) DO UPDATE SET
             title=excluded.title,url=excluded.url,
             published_at=COALESCE(excluded.published_at,metric_item.published_at),
             topic_slug=COALESCE(metric_item.topic_slug,excluded.topic_slug),
             last_seen_at=excluded.last_seen_at""",
        (platform, item_id, title, url, published_at, topic_slug, collected_at, collected_at),
    )


def _save_snapshot(db, platform: str, item_id: str, stat_date: str, collected_at: str,
                   values: dict, extra: dict | None = None) -> None:
    fields = ("views", "read_users", "share_users", "comments", "likes", "favorites", "shares")
    db.execute(
        """INSERT INTO metric_snapshot
           (platform,item_id,stat_date,collected_at,views,read_users,share_users,comments,likes,favorites,shares,extra_json)
           VALUES (?,?,?,?,?,?,?,?,?,?,?,?)
           ON CONFLICT(platform,item_id,stat_date) DO UPDATE SET
             collected_at=excluded.collected_at,views=excluded.views,read_users=excluded.read_users,
             share_users=excluded.share_users,comments=excluded.comments,likes=excluded.likes,
             favorites=excluded.favorites,shares=excluded.shares,extra_json=excluded.extra_json""",
        (platform, item_id, stat_date, collected_at, *(values.get(k) for k in fields),
         json.dumps(extra or {}, ensure_ascii=False, separators=(",", ":"))),
    )


def _set_source(db, platform: str, state: str, error: str | None = None,
                success: bool = False, attempted_at: str | None = None) -> None:
    now = attempted_at or _stamp()
    db.execute(
        """INSERT INTO metric_source_run(platform,attempted_at,succeeded_at,state,error)
           VALUES (?,?,?,?,?) ON CONFLICT(platform) DO UPDATE SET
           attempted_at=excluded.attempted_at,
           succeeded_at=CASE WHEN ? THEN excluded.succeeded_at ELSE metric_source_run.succeeded_at END,
           state=excluded.state,error=excluded.error""",
        (platform, now, now if success else None, state, (error or "")[:500] or None, 1 if success else 0),
    )


def _load_wechat_client():
    spec = importlib.util.spec_from_file_location("workbench_wechat_publish", WECHAT_PUBLISH)
    if not spec or not spec.loader:
        raise RuntimeError("无法加载公众号凭证工具")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _wechat_datacube(client, endpoint: str, payload: dict) -> dict:
    from urllib.parse import urlencode

    token = client.get_token()
    url = f"{WX_API_ROOT}/{endpoint}?{urlencode({'access_token': token})}"
    data = client.request(url, json.dumps(payload, ensure_ascii=False).encode("utf-8"),
                          {"Content-Type": "application/json"})
    return data


def _wechat_date_range() -> list[date]:
    end = _now().date() - timedelta(days=1)
    start = max(WX_DATA_START, end - timedelta(days=29))
    if end < start:
        return []
    return [start + timedelta(days=n) for n in range((end - start).days + 1)]


def sync_wechat() -> dict:
    attempted = _stamp()
    count = 0
    errors = []
    delay = False
    try:
        client = _load_wechat_client()
        dates = _wechat_date_range()
        db = _db()
        try:
            for pub_day in dates:
                day_text = pub_day.isoformat()
                try:
                    response = _wechat_datacube(client, "getarticletotaldetail", {
                        "begin_date": day_text, "end_date": day_text,
                    })
                    delay = delay or str(response.get("is_delay", "false")).lower() == "true"
                    rows = response.get("list")
                    if rows is None:
                        raise RuntimeError("微信接口未返回文章列表")
                    collected = _stamp()
                    db.execute("BEGIN")
                    for row in rows:
                        item_id = str(row.get("msgid") or "").strip()
                        title = str(row.get("title") or "").strip()
                        if not item_id or not title:
                            continue
                        url = row.get("content_url")
                        _save_item(db, "wechat", item_id, title,
                                   url if isinstance(url, str) and url.startswith("https://") else None,
                                   str(row.get("ref_date") or day_text), collected)
                        for detail in row.get("detail_list") or []:
                            stat_day = str(detail.get("stat_date") or "")
                            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", stat_day):
                                continue
                            values = {
                                "read_users": detail.get("read_user"),
                                "share_users": detail.get("share_user"),
                                "comments": detail.get("comment_count"),
                                "likes": detail.get("like_user"),
                                "favorites": detail.get("collection_user"),
                            }
                            extra = {k: detail[k] for k in (
                                "praise_money", "read_delivery_rate", "read_finish_rate",
                                "read_avg_activetime", "read_subscribe_user"
                            ) if k in detail}
                            _save_snapshot(db, "wechat", item_id, stat_day, collected, values, extra)
                            count += 1
                    db.commit()
                except Exception as exc:  # preserve successful dates and continue the 30-day scan
                    db.rollback()
                    errors.append(f"{day_text}: {str(exc)[:160]}")
            ok = len(errors) < len(dates) if dates else True
            state = "partial" if errors and ok else ("failed" if errors else ("delayed" if delay else "succeeded"))
            error = "; ".join(errors[:3]) if errors else ("微信接口提示数据延迟" if delay else None)
            _set_source(db, "wechat", state, error, success=ok, attempted_at=attempted)
            db.commit()
        finally:
            db.close()
        return {"ok": not errors, "state": state, "count": count,
                "from_date": dates[0].isoformat() if dates else None,
                "to_date": dates[-1].isoformat() if dates else None,
                "is_delay": delay, "synced_at": attempted, "error": error}
    except Exception as exc:
        message = "公众号凭证不可用或数据接口失败"
        if "权限" in str(exc) or "微信错误" in str(exc):
            message = str(exc)[:300]
        db = _db()
        try:
            _set_source(db, "wechat", "failed", message, attempted_at=attempted)
            db.commit()
        finally:
            db.close()
        return {"ok": False, "state": "failed", "count": count,
                "synced_at": attempted, "error": message}


def sync_xhs(headless: bool = True) -> dict:
    attempted = _stamp()
    if not XHS_COLLECTOR.is_file():
        return {"ok": False, "state": "failed", "error": "小红书采集器未安装", "synced_at": attempted}
    try:
        proc = subprocess.run(
            ["node", str(XHS_COLLECTOR), "collect", "--headless" if headless else "--visible"],
            cwd=ROOT, capture_output=True, text=True, timeout=180,
        )
        if proc.returncode:
            try:
                result = json.loads(proc.stdout.strip().splitlines()[-1])
                message = result.get("error") or "小红书创作者中心暂不可读取"
            except (ValueError, IndexError):
                message = "小红书创作者中心暂不可读取"
            db = _db()
            try:
                _set_source(db, "xhs", "failed", message, attempted_at=attempted)
                db.commit()
            finally:
                db.close()
            return {"ok": False, "state": "failed", "error": message, "synced_at": attempted}
        result = json.loads(proc.stdout.strip().splitlines()[-1])
        notes = result.get("items")
        if not isinstance(notes, list):
            raise RuntimeError("小红书返回数据格式不正确")
        count = 0
        stat_day = _now().date().isoformat()
        db = _db()
        try:
            db.execute("BEGIN")
            for note in notes:
                item_id = str(note.get("id") or "").strip()
                title = str(note.get("title") or "").strip()
                url = note.get("url")
                if not item_id or not title or not isinstance(url, str) or not url.startswith("https://"):
                    continue
                published = note.get("publishedAt")
                if published and not isinstance(published, str):
                    published = None
                _save_item(db, "xhs", item_id, title, url, published, attempted)
                values = {key: note.get(key) for key in ("views", "comments", "likes", "favorites", "shares")}
                _save_snapshot(db, "xhs", item_id, stat_day, attempted, values)
                count += 1
            _set_source(db, "xhs", "succeeded", success=True, attempted_at=attempted)
            db.commit()
        except Exception:
            db.rollback()
            raise
        finally:
            db.close()
        return {"ok": True, "state": "succeeded", "count": count, "synced_at": attempted}
    except Exception as exc:
        message = str(exc)[:300] or "小红书创作者中心暂不可读取"
        db = _db()
        try:
            _set_source(db, "xhs", "failed", message, attempted_at=attempted)
            db.commit()
        finally:
            db.close()
        return {"ok": False, "state": "failed", "error": message, "synced_at": attempted}


def open_xhs_login() -> dict:
    attempted = _stamp()
    try:
        proc = subprocess.run(["node", str(XHS_COLLECTOR), "login"], cwd=ROOT,
                              capture_output=True, text=True, timeout=10)
        if proc.returncode:
            result = json.loads(proc.stdout.strip().splitlines()[-1])
            return {"ok": False, "error": result.get("error", "无法打开登录浏览器")}
        return {"ok": True, "message": "已打开专用浏览器，请手动登录小红书创作者中心"}
    except Exception:
        return {"ok": False, "error": "无法启动 Chrome；请检查本机 Chrome 和 Node.js 22"}


def sync_all(include_xhs: bool = True) -> dict:
    if not SYNC_LOCK.acquire(False):
        return {"busy": True}
    try:
        sources = {"wechat": sync_wechat()}
        if include_xhs:
            sources["xhs"] = sync_xhs()
        return {"busy": False, "sources": sources}
    finally:
        SYNC_LOCK.release()


def _review_for_item(platform: str, published_at: str | None, snapshots: list[dict]) -> dict:
    result = {}
    if not published_at:
        return result
    try:
        published = datetime.fromisoformat(published_at.replace("Z", "+00:00"))
        if published.tzinfo is None:
            published = published.replace(tzinfo=TZ)
        published = published.astimezone(TZ)
    except ValueError:
        try:
            published = datetime.combine(date.fromisoformat(published_at[:10]), day_time.min, TZ)
        except ValueError:
            return result
    for age in (1, 3, 7):
        if platform == "wechat":
            target_date = (published.date() + timedelta(days=age)).isoformat()
            result[str(age)] = next((s for s in snapshots if s["stat_date"] == target_date), None)
        else:
            target = published + timedelta(days=age)
            # Daily 08:15 collection may occur up to 48 hours after the exact
            # publication-time boundary; keep a daily sample instead of losing it.
            cutoff = target + timedelta(hours=48)
            result[str(age)] = next((s for s in snapshots
                                     if datetime.fromisoformat(s["collected_at"]).astimezone(TZ) >= target
                                     and datetime.fromisoformat(s["collected_at"]).astimezone(TZ) < cutoff), None)
    return result


def get_metrics(platform: str | None = None, topic_slug: str | None = None) -> dict:
    db = _db()
    try:
        where, params = [], []
        if platform in ("wechat", "xhs"):
            where.append("i.platform=?")
            params.append(platform)
        if topic_slug:
            where.append("i.topic_slug=?")
            params.append(topic_slug)
        sql = "SELECT i.* FROM metric_item i"
        if where:
            sql += " WHERE " + " AND ".join(where)
        sql += " ORDER BY COALESCE(i.published_at,'') DESC,i.platform,i.title"
        items = []
        for row in db.execute(sql, params).fetchall():
            item = dict(row)
            snapshots = [dict(s) for s in db.execute(
                "SELECT * FROM metric_snapshot WHERE platform=? AND item_id=? ORDER BY stat_date",
                (item["platform"], item["item_id"]),
            ).fetchall()]
            if snapshots:
                for snap in snapshots:
                    try:
                        snap["extra"] = json.loads(snap.pop("extra_json") or "{}")
                    except ValueError:
                        snap["extra"] = {}
                item["latest"] = snapshots[-1]
            else:
                item["latest"] = None
            item["reviews"] = _review_for_item(item["platform"], item["published_at"], snapshots)
            items.append(item)
        sources = {row["platform"]: dict(row) for row in db.execute(
            "SELECT * FROM metric_source_run").fetchall()}
        return {"items": items, "sources": sources, "last_sync": max(
            (s.get("succeeded_at") or "" for s in sources.values()), default="") or None}
    finally:
        db.close()


def set_topic(platform: str, item_id: str, topic_slug: str) -> None:
    if platform not in ("wechat", "xhs"):
        raise ValueError("平台类型无效")
    db = _db()
    try:
        if topic_slug:
            topic = (TOPICS / topic_slug).resolve()
            if not topic.is_dir() or topic.parent != TOPICS.resolve():
                raise ValueError("主题不存在")
        cur = db.execute("UPDATE metric_item SET topic_slug=? WHERE platform=? AND item_id=?",
                         (topic_slug or None, platform, item_id))
        if not cur.rowcount:
            raise FileNotFoundError("作品不存在")
        db.commit()
    finally:
        db.close()


def start_scheduler() -> None:
    def run():
        last_day = None
        while True:
            now = _now()
            active = False
            if DB_PATH.is_file():
                try:
                    db = _db()
                    active = db.execute("SELECT 1 FROM metric_source_run LIMIT 1").fetchone() is not None
                    db.close()
                except Exception:
                    active = False
            if active and now.time() >= day_time(8, 15) and last_day != now.date():
                try:
                    result = sync_all(include_xhs=PROFILE_DIR.exists())
                    if result.get("busy"):
                        time.sleep(30)
                        continue
                except Exception:
                    time.sleep(30)
                    continue
                last_day = now.date()
            time.sleep(30)
    threading.Thread(target=run, name="media-metrics-scheduler", daemon=True).start()


def start_xhs_login() -> dict:
    return open_xhs_login()


def metrics_config_path() -> Path:
    _private_dir()
    return DB_PATH

