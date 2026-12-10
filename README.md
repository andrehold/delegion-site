# delegion-site

The website of **Delegion**, an autonomous software team: a line of eight AI agents that takes a request from a GitHub issue to reviewed, merged code, and asks a person only when the call is theirs to make.

This site is built by Delegion itself. Every section started as an issue in this repo; the issues, design docs and merged pull requests are all here.

- Design: [docs/superpowers/specs/2026-12-09-delegion-site-design.md](docs/superpowers/specs/2026-12-09-delegion-site-design.md)
- Plan and issue breakdown: [docs/superpowers/plans/2026-12-09-delegion-site.md](docs/superpowers/plans/2026-12-09-delegion-site.md)

## What's here

A static site with no build step: `index.html`, `styles.css`, self-hosted fonts in `fonts/` (SIL Open Font License, texts alongside), `impressum.html` and `datenschutz.html`. Nothing is loaded from other hosts.

Three articles, the "Field notes", are being added next to it: `governance.html`, `tokenmaxxing.html` and `agentic-process.html` ([design](docs/superpowers/specs/2026-12-10-field-notes-design.md), [plan](docs/superpowers/plans/2026-12-10-field-notes.md)).

## Checks

```
python3 checks/site_checks.py . && python3 -m unittest discover -s tests
```

`checks/site_checks.py` checks that the HTML is well-formed, that nothing is fetched from another host, that every in-page link and local link resolves, and that the site stays under 300 KB. `tests/` pins each section's copy and numbers. Both are protected: a factory job can add tests but can't change the ones that judge it.

## Before launch

- [ ] `grep -n '\[' *.html` finds no placeholders (`[EMAIL]`, `[LINKEDIN URL]`, `[N]`, legal text)
- [ ] Impressum and Datenschutz text supplied by the owner
- [ ] Footer "built by Delegion" numbers filled in
