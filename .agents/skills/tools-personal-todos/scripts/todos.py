#!/usr/bin/env python3
"""BN 本机个人待办。"""
import argparse
import json
import os
import re
import sqlite3
import sys
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[4]
DEFAULT_DB = ROOT / '.agents/local-config/personal-todos/todos.sqlite3'


def day(value):
    if value is None:
        return None
    if date.fromisoformat(value).isoformat() != value:
        raise ValueError('日期格式应为 YYYY-MM-DD')
    return value


def key(text):
    return re.sub(r'\s+', ' ', text.strip()).casefold().rstrip('。.!！')


def connect(path, write=False):
    if not write and not path.exists():
        return None
    if write:
        path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
        fd = os.open(path, os.O_CREAT | os.O_RDWR, 0o600)
        os.close(fd)
    db = sqlite3.connect(str(path) if write else path.resolve().as_uri() + '?mode=ro', uri=not write)
    db.row_factory = sqlite3.Row
    if write:
        db.executescript('''
            CREATE TABLE IF NOT EXISTS todos (
                id INTEGER PRIMARY KEY AUTOINCREMENT, text TEXT NOT NULL,
                normalized TEXT NOT NULL, due TEXT, category TEXT, ref TEXT,
                created TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP, completed TEXT
            );
            CREATE UNIQUE INDEX IF NOT EXISTS pending_text ON todos(normalized) WHERE completed IS NULL;
        ''')
    return db


def row_data(row):
    data = dict(row)
    data['id'] = 'T' + str(data['id'])
    data.pop('normalized', None)
    return data


def task_sources():
    registry = ROOT / 'task/registry.md'
    hot = registry.read_text().split('## 冷任务', 1)[0]
    paths = list(dict.fromkeys(re.findall(r'`(task/(?:daily/[^`/]+|workbench)/)`', hot)))
    result = []
    for rel in paths:
        folder = ROOT / rel
        readme = folder / 'README.md'
        if not readme.is_file():
            continue
        handoffs = sorted((folder / 'handoff').glob('*.md'), key=lambda f: f.name, reverse=True)
        result.append({'readme': str(readme.relative_to(ROOT)),
                       'handoff': str(handoffs[0].relative_to(ROOT)) if handoffs else None})
    return result


def make_plan(rows, sources, today):
    buckets = {'date': today, 'overdue': [], 'today': [], 'undated': [], 'task_sources': task_sources()}
    merged = {}
    for item in [*rows, *sources]:
        text = item.get('text', '').strip()
        if not text:
            continue
        due = day(item.get('due'))
        if due and due > today:
            continue
        normalized = key(text)
        if normalized in merged:
            existing = merged[normalized]
            if item.get('ref') and item['ref'] not in existing['sources']:
                existing['sources'].append(item['ref'])
            continue
        entry = {'text': text, 'due': due, 'sources': [item['ref']] if item.get('ref') else []}
        if item.get('id'):
            entry['id'] = item['id']
        merged[normalized] = entry
        bucket = 'undated' if due is None else 'overdue' if due < today else 'today'
        buckets[bucket].append(entry)
    return buckets


def add(db, item):
    text = item.get('text', '').strip()
    normalized = key(text)
    if not normalized:
        raise ValueError('待办内容不能为空')
    due = day(item.get('due'))
    existing = db.execute('SELECT * FROM todos WHERE normalized=? AND completed IS NULL', (normalized,)).fetchone()
    if existing:
        return {'added': False, 'todo': row_data(existing)}
    cur = db.execute('INSERT INTO todos(text,normalized,due,category,ref) VALUES(?,?,?,?,?)',
                     (text, normalized, due, item.get('category'), item.get('ref')))
    return {'added': True, 'todo': row_data(db.execute('SELECT * FROM todos WHERE id=?', (cur.lastrowid,)).fetchone())}


def main():
    parser = argparse.ArgumentParser(description='BN 本机个人待办')
    parser.add_argument('--db', type=Path, default=DEFAULT_DB, help='SQLite 路径，验收时使用临时路径')
    sub = parser.add_subparsers(dest='command', required=True)
    a = sub.add_parser('add')
    a.add_argument('text')
    a.add_argument('--due')
    a.add_argument('--category')
    a.add_argument('--ref')
    sub.add_parser('list')
    d = sub.add_parser('done')
    d.add_argument('id')
    sub.add_parser('capture')
    p = sub.add_parser('plan')
    p.add_argument('--date', default=datetime.now(ZoneInfo('Asia/Shanghai')).date().isoformat())
    p.add_argument('--sources', help='从任务 README 和交接整理的行动 JSON 文件，- 表示标准输入')
    args = parser.parse_args()
    candidates = None
    if args.command == 'capture':
        candidates = json.load(sys.stdin)
        if not isinstance(candidates, list) or any(not isinstance(x, dict) for x in candidates):
            raise ValueError('capture 需要候选对象数组')
        candidates = [x for x in candidates if x.get('explicit') is True and x.get('state') == 'pending'
                      and x.get('owner') == 'self' and x.get('kind') == 'action']
    write = args.command == 'add' or (args.command == 'capture' and bool(candidates))
    db = connect(args.db, write)
    try:
        if args.command == 'add':
            with db:
                result = add(db, vars(args))
        elif args.command == 'capture':
            if not candidates:
                result = []
            else:
                with db:
                    result = [add(db, x) for x in candidates]
        elif args.command == 'done':
            if not re.fullmatch(r'T[1-9][0-9]*', args.id):
                raise ValueError('编号应为 T1 这样的格式')
            row = db.execute('SELECT * FROM todos WHERE id=?', (int(args.id[1:]),)).fetchone() if db else None
            if not row:
                raise ValueError('找不到待办 ' + args.id)
            # 以写连接更新归档状态。
            db.close()
            db = connect(args.db, True)
            with db:
                db.execute('UPDATE todos SET completed=COALESCE(completed,CURRENT_TIMESTAMP) WHERE id=?', (int(args.id[1:]),))
                result = row_data(db.execute('SELECT * FROM todos WHERE id=?', (int(args.id[1:]),)).fetchone())
        else:
            rows = [row_data(r) for r in db.execute('SELECT * FROM todos WHERE completed IS NULL ORDER BY id')] if db else []
            if args.command == 'list':
                result = rows
            else:
                today = day(args.date)
                sources = []
                if args.sources:
                    sources = json.load(sys.stdin) if args.sources == '-' else json.loads(Path(args.sources).read_text())
                    if not isinstance(sources, list) or any(not isinstance(x, dict) for x in sources):
                        raise ValueError('计划来源需要行动对象数组')
                result = make_plan(rows, sources, today)
        print(json.dumps(result, ensure_ascii=False, indent=2))
    finally:
        if db:
            db.close()


if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, sqlite3.Error) as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(1)
