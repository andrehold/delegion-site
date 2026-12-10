"""The structure every field note (article page) must follow.

note_problems(path) returns one line per problem; an empty list means the page
is fine. This file is protected: jobs import it, never change it.
Design: docs/superpowers/specs/2026-12-10-field-notes-design.md
"""
from html.parser import HTMLParser

from helpers import VOID, _read

PARTS = ["short", "problem", "rule", "evidence", "start"]


class _Note(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.problems, self.order, self.visuals = [], [], set()
        self.h1, self.h1_in_header, self.wide, self.tall = 0, 0, 0, 0
        self.title, self.description = "", ""
        self._open = []  # (tag, part): part is "header", a section id, or None

    def handle_starttag(self, tag, attrs):
        self._start(tag, attrs)
        if tag not in VOID:
            self._open.append((tag, self._part(tag, dict(attrs))))

    def handle_startendtag(self, tag, attrs):
        self._start(tag, attrs)

    def handle_endtag(self, tag):
        for i in range(len(self._open) - 1, -1, -1):
            if self._open[i][0] == tag:
                del self._open[i:]
                break

    def handle_data(self, data):
        if self._open and self._open[-1][0] == "title" and not self._inside("svg"):
            self.title += data

    def _inside(self, tag):
        return any(t == tag for t, _ in self._open)

    @staticmethod
    def _part(tag, a):
        if tag == "header" and "note-head" in (a.get("class") or "").split():
            return "header"
        return a.get("id") if tag == "section" else None

    def _start(self, tag, attrs):
        a = dict(attrs)
        classes = (a.get("class") or "").split()
        parts = {part for _, part in self._open if part}
        line = self.getpos()[0]
        if tag == "section" and a.get("id") in PARTS + ["more", "contact"]:
            self.order.append(a["id"])
        if "visual" in classes:
            self.visuals |= parts
        if tag == "h1":
            self.h1 += 1
            self.h1_in_header += "header" in parts
        if tag == "svg":
            self.wide += "wide" in classes
            self.tall += "tall" in classes
            labelled = a.get("role") == "img" and (a.get("aria-label") or "").strip()
            if a.get("aria-hidden") != "true" and not labelled:
                self.problems.append(f"line {line}: svg needs aria-hidden, or role=img with an aria-label")
        if tag in ("script", "img") or "style" in a:
            self.problems.append(f"line {line}: <{tag}> {'with a style attribute ' if 'style' in a else ''}is not allowed")
        if tag == "meta" and a.get("name") == "description":
            self.description = (a.get("content") or "").strip()
        if tag == "a" and self._inside("nav") and not (a.get("href") or "").startswith("index.html#"):
            self.problems.append(f"line {line}: nav link {a.get('href')!r} must start with index.html#")


def note_problems(path: str) -> list[str]:
    page = _Note()
    page.feed(_read(path))
    page.close()
    found = page.problems
    if (page.h1, page.h1_in_header) != (1, 1):
        found.append("the page needs exactly one h1, inside <header class=\"note-head\">")
    expected = PARTS + (["more"] if "more" in page.order else []) + ["contact"]
    if page.order != expected:
        found.append(f"sections are out of order or missing: {page.order}, expected {expected}")
    for part in ["header"] + [p for p in page.order if p != "contact"]:
        if part not in page.visuals:
            found.append(f"{part}: no element with class visual")
    if page.wide != page.tall:
        found.append(f"{page.wide} wide svg but {page.tall} tall: each wide diagram needs a tall one for phones")
    name, sep, site = page.title.strip().rpartition("· ")
    if not (name.strip() and sep and site == "Delegion"):
        found.append(f"title {page.title!r} must be \"<article> · Delegion\"")
    if not page.description:
        found.append("meta description is missing or empty")
    return found
