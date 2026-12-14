# Project: delegion-site

What the factory's agents need to know about this repo. Everything here is a
fact about the project; how an agent behaves lives in the factory plugin.
Edits to this file are protected like `config.json`: a job can't change what
judges it.

The design doc is the authority for this site:
`docs/superpowers/specs/2026-12-09-delegion-site-design.md`. For the three
articles it is `docs/superpowers/specs/2026-12-10-field-notes-design.md`, with
the mock beside it. The issue
breakdown, with each issue's exact copy and tests, is in
`docs/superpowers/plans/2026-12-09-delegion-site.md`.

## Scope

The public one-page website of Delegion: `index.html`, `styles.css`, the
self-hosted fonts in `fonts/`, `impressum.html` and `datenschutz.html`. A
static site with no build step and no framework. Each issue fills one section
of `index.html`.

Three articles ("Field notes") sit next to it: `governance.html`,
`tokenmaxxing.html` and `agentic-process.html`. Each fills one fixed structure,
with a strong visual in every part.

Out of scope: a blog index or any other article, case-study pages, a German version, analytics, forms,
JavaScript frameworks, deployment, and anything outside the design doc.

## Changes

Every change to this repo starts as a GitHub issue with the `factory` label and
is built by the factory, not edited by hand. This holds for work asked for in a
chat session too: open the issue first.

## Risk

- **low**: copy or style tweaks inside one section.
- **medium**: a new section, or a change that touches the nav, the tokens or
  the page frame.
- **high**: the legal pages, and any change to personal claims or numbers.

## Surfaces

- **ui**: every `.html` file and `styles.css`.
- **security**: the no-third-party rule. Nothing may load from another host
  (fonts, scripts, images, styles, embeds, trackers).

## Users

Founders, CEOs and CTOs of scale-ups and mid-sized companies with some AI
knowledge, not developers. They read the page in two minutes and look for
proof: numbers, governance, and the person behind it. Plain words, no jargon,
no hype.

## UI conventions

- All colours come from the custom properties in `styles.css` `:root`.
  Site: `--ground #070b14`, `--ink #eef2ff`, `--muted #a3acc2`,
  `--line rgba(238,242,255,.12)`, `--brand #5b8cff`, `--brand-ink #070b14`
  (text on brand). Product visual only: `--p-ground #05090b`,
  `--p-panel #0b1115`, `--p-line rgba(250,250,255,.08)`, `--p-ink #f3f5f7`,
  `--p-muted #9aa3ab`, `--p-faint #7a858d`, `--p-live #c8ff00`,
  `--p-changes #ffb547`, `--p-human #ff8a7e`. Lime appears only inside the
  product visual.
- Type: `--sans` Plus Jakarta Sans (400–800) for headings and body; `--mono`
  JetBrains Mono (400–600) for numbers, labels and the board. Self-hosted,
  `font-display: swap`, system fallbacks.
- Section ids are fixed: `top`, `how`, `control`, `return`, `pattern`,
  `about`, `contact`. One `<h1>` on the page, in `#top`. This is for
  `index.html`; articles follow `note_problems` in `tests/note_checks.py`.
- Works at 375 px width: nothing scrolls the page sideways. WCAG AA contrast,
  a visible `:focus-visible` ring, semantic HTML, real links and buttons.
- Placeholders are always in square brackets, e.g. `[EMAIL]`.
- No emoji, no gradient washes, no stock imagery.

## Security hot spots

- No request to any other host. `<a href>` links out and `mailto:` are fine.
- No forms and no inline event handlers.

## Always escalate

The approver sends these to a human whatever the reviews say:

- Any change to `impressum.html` or `datenschutz.html` beyond the placeholder
  pages. Agents never write legal text.
- Any copy that names a client, an employer or the owner's industry, or that
  frames AI as replacing people.
- Any number on the page that is not listed in the design doc's "Where the
  numbers come from". In the articles, numbers in the field notes design doc's
  "Evidence from this repo" and "Outside sources" also count as listed.

## Tests and checks

`factory/checks.sh` runs `python3 checks/site_checks.py .` (well-formed HTML,
no third-party requests, anchors and local links resolve, under 300 KB) and
`python3 -m unittest discover -s tests`.

New tests go in new files, `tests/test_<section>.py`, using the helpers in
`tests/helpers.py` (`visible_text`, `section_text`, `ids`, `links`, `count`,
`css`, `css_vars`, `contrast`). Each article's test file also asserts that
`note_problems("<page>.html")` from `tests/note_checks.py` returns an empty list. Existing files in `tests/` and `checks/` are
protected paths.
