#!/usr/bin/env python3
"""Generic checks for the Delegion site, run by factory/checks.sh.

Every served .html file has balanced tags (void elements aside; optional end
tags such as </p> must still be written), nothing is fetched from another host,
every in-page anchor and local link resolves, and the served files stay under
300 KB. Python standard library only.
"""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

LIMIT_KB = 300
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
FETCHING = {"link": "href", "script": "src", "img": "src", "source": "src", "iframe": "src"}
REMOTE = re.compile(r"^(?:https?:)?//", re.I)
SCHEME = re.compile(r"^[a-z][a-z0-9+.-]*:", re.I)
CSS_REFS = re.compile(r"""url\(\s*['"]?([^'")\s]+)|@import\s+(?:url\(\s*)?['"]?([^'")\s;]+)""", re.I)


class _Parser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.errors, self.fetches, self.hrefs, self.ids = [], [], [], [], set()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.add(a["id"])
        if tag == "a" and a.get("href") is not None:
            self.hrefs.append(a["href"])
        if a.get(FETCHING.get(tag, "")):
            self.fetches.append(a[FETCHING[tag]])
        if tag not in VOID:
            self.stack.append((tag, self.getpos()[0]))

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        line = self.getpos()[0]
        if self.stack and self.stack[-1][0] == tag:
            self.stack.pop()
            return
        open_tags = [t for t, _ in self.stack]
        if tag in open_tags:
            top, top_line = self.stack[-1]
            self.errors.append(f"line {line}: </{tag}> closes over <{top}> opened on line {top_line}")
            del self.stack[len(open_tags) - 1 - open_tags[::-1].index(tag):]
        else:
            self.errors.append(f"line {line}: </{tag}> has no opening tag")


def _parse(html: str) -> _Parser:
    p = _Parser()
    p.feed(html)
    p.close()
    return p


def served_files(root: Path) -> list[Path]:
    files = sorted(root.glob("*.html")) + sorted(root.glob("*.css"))
    fonts = root / "fonts"
    if fonts.is_dir():
        files += sorted(f for f in fonts.rglob("*") if f.is_file())
    return files


def wellformed(html: str) -> list[str]:
    p = _parse(html)
    return p.errors + [f"line {line}: <{tag}> is never closed" for tag, line in p.stack]


def third_party(text: str) -> list[str]:
    urls = _parse(text).fetches if "<" in text else []
    urls += [a or b for a, b in CSS_REFS.findall(text)]
    return [f"fetches from another host: {u}" for u in urls if REMOTE.match(u)]


def anchors(html: str, root: Path) -> list[str]:
    p = _parse(html)
    errors = []
    for href in p.hrefs:
        if href.startswith("#"):
            if href[1:] and href[1:] not in p.ids:
                errors.append(f'href="{href}" has no element with id="{href[1:]}"')
        elif not (SCHEME.match(href) or href.startswith("//")):
            path = re.split(r"[?#]", href, maxsplit=1)[0]
            if path and not (root / path).exists():
                errors.append(f'href="{href}" points at a missing file')
    return errors


def total_kb(root: Path) -> float:
    return sum(f.stat().st_size for f in served_files(root)) / 1024


def main(argv: list[str]) -> int:
    root = Path(argv[0]) if argv else Path(".")
    errors = []
    for f in served_files(root):
        if f.suffix == ".html":
            text = f.read_text(encoding="utf-8")
            errors += [f"{f.name}: {e}" for e in wellformed(text) + third_party(text) + anchors(text, root)]
        elif f.suffix == ".css":
            errors += [f"{f.name}: {e}" for e in third_party(f.read_text(encoding="utf-8"))]
    size = total_kb(root)
    if size > LIMIT_KB:
        errors.append(f"served files total {size:.0f} KB, over the {LIMIT_KB} KB budget")
    for e in errors:
        print(e)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
