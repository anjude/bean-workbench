#!/usr/bin/env python3
"""检查工作台 HTML 文档的基本结构、静态资源和链接。"""

import argparse
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


class DocumentChecker(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.path = path
        self.tags = set()
        self.ids = set()
        self.links = []
        self.errors = []
        self.marker = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.tags.add(tag)
        if tag == "meta" and attrs.get("name") == "workbench-document" and attrs.get("content") == "1":
            self.marker = True
        if attrs.get("id"):
            if attrs["id"] in self.ids:
                self.errors.append(f"重复 id：{attrs['id']}")
            self.ids.add(attrs["id"])
        if tag == "a" and attrs.get("href"):
            self.links.append((attrs["href"], False))
        if tag in {"script", "img", "iframe", "source", "video", "audio"} and attrs.get("src"):
            self.links.append((attrs["src"], True))
        if tag == "link" and attrs.get("href"):
            self.links.append((attrs["href"], True))

    def validate(self):
        for tag in ("html", "head", "title", "body", "main"):
            if tag not in self.tags:
                self.errors.append(f"缺少 <{tag}> 元素")
        if not self.marker:
            self.errors.append("缺少 workbench-document 标记")
        for raw, resource in self.links:
            url = urlsplit(raw)
            if url.scheme in {"http", "https"} or url.netloc:
                if resource:
                    self.errors.append(f"资源引用外部地址：{raw}")
                continue
            if url.scheme in {"mailto", "tel"} and not resource:
                continue
            if url.scheme == "data" and resource:
                continue
            if url.scheme:
                self.errors.append(f"不支持的链接：{raw}")
                continue
            if not url.path:
                if url.fragment and unquote(url.fragment) not in self.ids:
                    self.errors.append(f"页内锚点不存在：{raw}")
            elif resource:
                self.errors.append(f"资源应内嵌：{raw}")
            elif not (self.path.parent / unquote(url.path)).exists():
                self.errors.append(f"链接不存在：{raw}")
        return self.errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path, help="需要检查的 HTML 文件")
    args = parser.parse_args()
    failed = False
    for path in args.files:
        try:
            content = path.read_text(encoding="utf-8")
            checker = DocumentChecker(path)
            checker.feed(content)
            checker.close()
            errors = checker.validate()
        except (OSError, UnicodeError, ValueError) as error:
            errors = [str(error)]
        if errors:
            failed = True
            print(f"{path}：{len(errors)} 项问题")
            for error in errors:
                print(f"  - {error}")
        else:
            print(f"{path}：通过")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
