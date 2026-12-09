"""Shared helpers for the site's tests. Paths are relative to the repo root.

This file is protected: jobs add new test files that import it, never change it.
"""
import re
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
SKIP = {"script", "style", "title"}
BLOCK = {"address", "article", "aside", "blockquote", "br", "dd", "div", "dl", "dt", "figcaption", "figure",
         "footer", "form", "h1", "h2", "h3", "h4", "h5", "h6", "header", "hr", "li", "main", "nav", "ol", "p",
         "section", "table", "td", "th", "tr", "ul"}


def _read(path: str) -> str:
    p = Path(path)
    return (p if p.is_absolute() else ROOT / p).read_text(encoding="utf-8")


def _squash(text: str) -> str:
    return " ".join(text.split())


class _Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.text, self.ids, self.links, self.counts, self.sections = [], set(), [], {}, {}
        self._open, self._skip, self._link = [], 0, None

    def _emit(self, data):
        self.text.append(data)
        if self._link is not None:
            self._link[1].append(data)
        for _, element_id in self._open:
            if element_id:
                self.sections[element_id].append(data)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.counts[tag] = self.counts.get(tag, 0) + 1
        if tag in SKIP:
            self._skip += 1
        if tag in BLOCK:
            self._emit(" ")
        if tag == "a":
            self._link = [a.get("href") or "", []]
            self.links.append(self._link)
        element_id = a.get("id")
        if element_id:
            self.ids.add(element_id)
            self.sections.setdefault(element_id, [])
        if tag not in VOID:
            self._open.append((tag, element_id))

    def handle_endtag(self, tag):
        if tag in SKIP:
            self._skip = max(0, self._skip - 1)
        if tag in BLOCK:
            self._emit(" ")
        if tag == "a":
            self._link = None
        for i in range(len(self._open) - 1, -1, -1):
            if self._open[i][0] == tag:
                del self._open[i:]
                break

    def handle_data(self, data):
        if not self._skip:
            self._emit(data)


def _page(path: str) -> _Page:
    p = _Page()
    p.feed(_read(path))
    p.close()
    return p


def visible_text(path: str = "index.html") -> str:
    return _squash("".join(_page(path).text))


def section_text(section_id: str, path: str = "index.html") -> str:
    return _squash("".join(_page(path).sections[section_id]))


def ids(path: str = "index.html") -> set[str]:
    return _page(path).ids


def links(path: str = "index.html") -> list[tuple[str, str]]:
    return [(href, _squash("".join(chunks))) for href, chunks in _page(path).links]


def count(tag: str, path: str = "index.html") -> int:
    return _page(path).counts.get(tag, 0)


def css(path: str = "styles.css") -> str:
    return _read(path)


def css_vars(path: str = "styles.css") -> dict[str, str]:
    found = {}
    for block in re.findall(r":root\s*\{([^}]*)\}", css(path)):
        for decl in block.split(";"):
            name, sep, value = decl.partition(":")
            if sep and name.strip().startswith("--"):
                found[name.strip()] = value.strip()
    return found


def contrast(fg: str, bg: str) -> float:
    def luminance(hex_colour: str) -> float:
        channels = [int(hex_colour.lstrip("#")[i:i + 2], 16) / 255 for i in (0, 2, 4)]
        r, g, b = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
        return 0.2126 * r + 0.7152 * g + 0.0722 * b

    lighter, darker = sorted((luminance(fg), luminance(bg)), reverse=True)
    return (lighter + 0.05) / (darker + 0.05)
