"""Finds remote loads that checks/site_checks.py third_party() lets through."""
import re
import unittest
from html.parser import HTMLParser

from helpers import ROOT

REMOTE = re.compile(r"^(?:https?:)?//", re.I)
CSS_REFS = re.compile(r"""url\(\s*['"]?([^'")\s]+)|['"]([^'"]+)['"]""", re.I)
SCRIPT_REFS = re.compile(r"""fetch\(\s*(['"`])((?:https?:)?//[^'"`]*)\1""", re.I)


def css_findings(text: str) -> list[str]:
    return [a or b for a, b in CSS_REFS.findall(text) if REMOTE.match(a or b)]


class _Scan(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.found, self._raw = [], None

    def handle_starttag(self, tag, attrs):
        self._raw = tag
        for name, value in attrs:
            value = (value or "").strip()
            if name.startswith("xmlns") or (tag == "a" and name == "href"):
                continue
            if name == "style":
                self.found += css_findings(value)
            elif name == "srcset":
                urls = [c.split()[0] for c in value.split(",") if c.split()]
                self.found += [u for u in urls if REMOTE.match(u)]
            elif REMOTE.match(value):
                self.found.append(value)

    def handle_endtag(self, tag):
        self._raw = None

    def handle_data(self, data):
        if self._raw == "style":
            self.found += css_findings(data)
        elif self._raw == "script":
            self.found += [url for _, url in SCRIPT_REFS.findall(data)]


def remote_loads(text: str, kind: str) -> list[str]:
    if kind == "css":
        return css_findings(text)
    scan = _Scan()
    scan.feed(text)
    scan.close()
    return scan.found


SAMPLES = [
    ("img srcset, second candidate", "html", '<img src="a.png" srcset="a.png 1x, https://cdn.example/b.png 2x">'),
    ("video poster protocol-relative", "html", '<video poster="//cdn.example/p.jpg"></video>'),
    ("object data", "html", '<object data="https://cdn.example/x.svg"></object>'),
    ("svg image href", "html", '<svg><image href="https://cdn.example/i.png"/></svg>'),
    ("svg use href", "html", '<svg><use href="https://cdn.example/s.svg#a"/></svg>'),
    ("css image-set quoted string", "css", '.a { background: image-set("https://cdn.example/a.png" 1x); }'),
    ("script fetch quote styles", "html",
     "<script>fetch(\"https://api.example/a\"); fetch('https://api.example/b'); fetch(`//api.example/c`);</script>"),
]


class RemoteLoadsTest(unittest.TestCase):
    def test_remote_loads_flagged(self):
        for name, kind, sample in SAMPLES:
            with self.subTest(case=name):
                self.assertTrue(remote_loads(sample, kind))

    def test_allowed_not_flagged(self):
        allowed = ('<a href="https://www.linkedin.com/in/x">x</a>'
                   '<a href="mailto:hi@example.com">mail</a>'
                   '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"></svg>')
        self.assertEqual(remote_loads(allowed, "html"), [])

    def test_site_files_have_no_remote_loads(self):
        files = sorted(ROOT.glob("*.html")) + sorted(ROOT.glob("*.css")) + sorted(ROOT.glob("*.svg"))
        for path in files:
            with self.subTest(file=path.name):
                kind = "css" if path.suffix == ".css" else "html"
                self.assertEqual(remote_loads(path.read_text(encoding="utf-8"), kind), [])
