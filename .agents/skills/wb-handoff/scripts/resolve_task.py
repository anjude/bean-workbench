#!/usr/bin/env python3
"""只读定位 BN 已有任务。绑定和改名由会话工具完成。"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
TASK_NAME = re.compile(r'[A-Z0-9]{4,}_.+')


def candidates(root):
    task = (root / 'task').resolve()
    if not task.is_relative_to(root):
        raise ValueError('工作台 task 路径指向工作台之外')
    registry = task / 'registry.md'
    hot_text = registry.read_text().split('## 冷任务', 1)[0] if registry.exists() else ''
    labels = {}
    hot = set()
    for line in hot_text.splitlines():
        match = re.search(r'`(task/[^`]+/)`', line)
        if match:
            p = (root / match.group(1)).resolve()
            if p.is_relative_to(task) and (p / 'README.md').is_file():
                hot.add(p)
                labels[p] = line.split('|')[1].strip()
    all_paths = set(hot)
    workbench = (task / 'workbench').resolve()
    if workbench.is_relative_to(task) and (workbench / 'README.md').is_file():
        all_paths.add(workbench)
    for folder in ['daily', 'projects', 'projects/archive/dev-flow', 'projects/archive/workbench', 'beannote/topics']:
        base = task / folder
        if not base.is_dir():
            continue
        for p in base.iterdir():
            resolved = p.resolve()
            if TASK_NAME.fullmatch(p.name) and resolved.is_relative_to(task) and (resolved / 'README.md').is_file():
                all_paths.add(resolved)
    return task, hot, all_paths, labels


def resolve(root, query):
    root = root.resolve()
    task, hot, paths, labels = candidates(root)
    query = query.strip()
    if not query:
        return {'status': 'missing', 'candidates': []}
    if '/' in query or query.startswith('.'):
        p = Path(query).expanduser()
        p = (p if p.is_absolute() else root / p).resolve()
        if p.name == 'README.md':
            p = p.parent
        if not p.is_relative_to(task):
            return {'status': 'outside', 'candidates': []}
        matches = [p] if p in paths else []
    else:
        needle = query.casefold()
        def exact(p):
            return needle in (p.name.casefold(), p.name.split('_', 1)[0].casefold(),
                              labels.get(p, '').casefold()) or (p == task / 'workbench' and needle == 'workbench')
        def partial(p):
            return needle in p.name.casefold() or needle in labels.get(p, '').casefold()
        matches = []
        for group in (hot, paths):
            matches = [p for p in group if exact(p)] or [p for p in group if partial(p)]
            if matches:
                break
    items = [{'path': str(p.relative_to(root)), 'title': p.name} for p in sorted(matches)]
    return {'status': 'unique' if len(items) == 1 else 'ambiguous' if items else 'not_found', 'candidates': items}


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--root', type=Path, default=ROOT)
    args = parser.parse_args()
    try:
        print(json.dumps(resolve(args.root, sys.stdin.read()), ensure_ascii=False, indent=2))
    except (OSError, ValueError) as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(1)
