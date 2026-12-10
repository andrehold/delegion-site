# Field notes Implementation Plan

> **For agentic workers:** Task 1 is done by hand in a Claude session. Tasks 2–4 are GitHub issues built by Delegion, one at a time, with `/factory issue <n>`, as in the 2026-12-09 plan. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Publish three articles (Governance, Tokenmaxxing, Agentic process) on one fixed page structure, with a strong visual in every part.

**Architecture:** One static HTML page per article next to `index.html`, sharing `styles.css`. Task 1 adds a protected structure check that every article must pass. Governance turns the mock into a real page and adds the shared styles; the other two reuse them.

**Tech Stack:** HTML, CSS, inline SVG; Python 3 standard library for checks and tests.

**Spec:** `docs/superpowers/specs/2026-12-10-field-notes-design.md`, with `2026-12-10-field-notes-mock.html` beside it as the visual reference.

## Global Constraints

- The constraints of the 2026-12-09 plan still apply (tokens, fonts, no other hosts, 375 px, WCAG AA, under 300 KB, English, copy rules).
- A strong visual in **every** part. Inline SVG or HTML and CSS only: no image files, no JavaScript.
- Symbols: blue ring = agent, blue square with a tick = script, white disc = person. Same meaning everywhere.
- All colours come from `:root`. Lime and the other `--p-*` colours stay on the home page.
- Only figures and sources listed in the spec's "Evidence from this repo" and "Outside sources". Nothing from its "Not to be used" list.
- Wherever this repo's figures appear, the page says they come from 12 changes to this one site.
- Frame AI as leverage, never as replacing people.
- One issue at a time, including issue 28, which edits the same `#return` section.

## Review Focus

1. **Diagram labels on a phone:** a wide diagram shrinks until its labels can't be read. Each `svg.wide` has an `svg.tall` partner. Pinned by `note_problems`.
2. **Screen readers:** every SVG has a text alternative or is hidden. Pinned by `note_problems`.
3. **Arriving from a shared link:** the title and description name the article, and the nav leads to the home page. Pinned by `note_problems`.
4. **Text on the white form:** readable against the light background. Pinned in Task 2 (`test_paper_contrast`).
5. **An article nobody can reach:** every article is linked from the home page and from the other articles. Pinned in Tasks 2–4 (`test_links`).

---

### Task 1: Groundwork (by hand) ([issue 30](https://github.com/andrehold/delegion-site/issues/30))

**Files:**
- Create: `tests/note_checks.py`, `tests/test_note_checks.py`
- Modify: `factory/project.md`, `README.md`, `docs/superpowers/specs/2026-12-09-delegion-site-design.md`
- Add: the new spec, mock and this plan

**Interfaces:**
- Produces `note_problems(path: str) -> list[str]` in `tests/note_checks.py`; an empty list means the page is fine. `path` is relative to the repo root, or absolute. It reports a problem unless:
  - the page has one `<h1>`, inside `<header class="note-head">`, which also holds an element with class `visual`;
  - sections with ids `short`, `problem`, `rule`, `evidence`, `start` appear in that order, followed by `more` if present, then `contact`;
  - each of those sections except `contact` holds an element with class `visual`;
  - every `<svg>` has `aria-hidden="true"`, or `role="img"` with a non-empty `aria-label`;
  - there are as many `svg` elements with class `tall` as with class `wide`;
  - there is no `<script>`, `<img>` or `style` attribute;
  - `<title>` ends in "· Delegion" with text before it, and `<meta name="description">` is non-empty;
  - every `<nav>` link starts with `index.html#`.

- [x] **Step 1: Write the failing tests** in `tests/test_note_checks.py`. `GOOD` is a minimal valid page; each test writes a changed copy to a temp file.

```python
def test_good_page(self): self.assertEqual(problems(GOOD), [])
def test_part_without_visual(self): self.assertTrue(problems(GOOD.replace('id="rule"><div class="visual">', 'id="rule"><div>')))
def test_parts_out_of_order(self): self.assertTrue(problems(GOOD.replace('id="problem"', 'id="x"').replace('id="rule"', 'id="problem"').replace('id="x"', 'id="rule"')))
def test_unlabelled_svg(self): self.assertTrue(problems(GOOD.replace(' aria-hidden="true"', "", 1)))
def test_wide_without_tall(self): self.assertTrue(problems(GOOD.replace('class="tall"', "")))
def test_default_title(self): self.assertTrue(problems(GOOD.replace("<title>A note · Delegion", "<title>Delegion")))
def test_nav_stays_on_page(self): self.assertTrue(problems(GOOD.replace('href="index.html#how"', 'href="#how"')))
def test_more_is_optional(self): self.assertEqual(problems(GOOD.replace(MORE, "")), [])
```

- [x] **Step 2: Run them**

Run: `python3 -m unittest discover -s tests`
Expected: an import error for `note_checks`.

- [x] **Step 3: Implement `note_problems`** with `html.parser`, then run the same command. Expected: `OK`.

- [x] **Step 4: Update the project's rules**

- `factory/project.md`:
  - Scope: add `governance.html`, `tokenmaxxing.html` and `agentic-process.html`, naming the new spec as their authority.
  - Out of scope: "a blog" becomes "a blog index or any article beyond those three".
  - UI conventions: "One `<h1>` on the page, in `#top`" applies to `index.html`; articles follow `note_problems`.
  - Always escalate: numbers listed in the new spec's "Evidence from this repo" and "Outside sources" count as listed.
- 2026-12-09 design doc:
  - Non-goals: "Blog" becomes "Blog (three articles were added later, see `2026-12-10-field-notes-design.md`)".
  - "Where the numbers come from": copy in the "Evidence from this repo" table. The rule on publishing API-price estimates was already updated with issue 28.
- `README.md`, "What's here": name the three pages.

- [x] **Step 5: Check, commit, and open a pull request**

Run: `bash factory/checks.sh`. Expected: exit 0.

```bash
git switch -c docs/field-notes
git add docs tests/note_checks.py tests/test_note_checks.py factory/project.md README.md
git commit -m "docs: field notes design, plan and structure checks"
git push -u origin docs/field-notes
gh pr create --fill
```

The owner merges it. Delegion builds from `main`, so Task 2 can't start before that.

---

### Task 2: Issue — Governance article ([issue 31](https://github.com/andrehold/delegion-site/issues/31))

**Files:** Create `governance.html`, `tests/test_governance.py`. Modify `styles.css`, `index.html` (`#control` only).

**Interfaces:**
- Consumes `note_problems`.
- Produces, for Tasks 3 and 4:
  - Styles under `.note`: `.note-head`, `.short`, `.duo`, `.panel`, `.key`, `.big`, `.blank`, `.more`, and the `.wide` / `.tall` pair.
  - New `:root` tokens: `--panel: #0b1120`, `--brand-dim: #2a3a66`, `--paper-muted: #3c4763`, `--paper-line: #8390ad`.
  - `.note-link`, the home page's link to an article.

- [x] **Step 1: File the issue** — title "Field note: Governance", label `factory`.

Issue body:
> Turn `docs/superpowers/specs/2026-12-10-field-notes-mock.html` into `governance.html`. Read `docs/superpowers/specs/2026-12-10-field-notes-design.md` first.
>
> - Keep the mock's copy, drawings and layout exactly, apart from the changes below.
> - Link `styles.css` instead of the mock's inline styles and embedded fonts. Move the mock's article styles there, every selector scoped under `.note`, so the home page doesn't change. Replace literal colours with tokens, adding `--panel: #0b1120`, `--brand-dim: #2a3a66`, `--paper-muted: #3c4763` and `--paper-line: #8390ad` to `:root`. Use classes instead of `style` attributes.
> - Local links have no `../` prefix.
> - Section ids: `short`, `problem`, `rule`, `evidence`, `start`. Put class `visual` on each part's main visual, including the mandate in the header.
> - Leave out "More field notes": the other articles don't exist yet. Keep its styles in `styles.css`.
> - Title "Give every agent a mandate · Delegion". Description: "How to give AI agents real work under control, with evidence from 12 changes to this site."
> - In `index.html`, at the end of the `.body` in `#control`, add `<p class="note-link"><a href="governance.html">Field note: Give every agent a mandate</a></p>`, at least 44 px tall.
> - Add `tests/test_governance.py` with the tests below.
>
> Done when `bash factory/checks.sh` passes and the page has been checked in a browser at 1280 px and 375 px.

```python
def test_structure(self): self.assertEqual(note_problems("governance.html"), [])
def test_evidence(self):
    t = section_text("evidence", "governance.html")
    self.assertEqual(t.count("8 of 12"), 2)
    for s in ("Delegion made to this site", "seven of them because a written rule said so", "4 went through without one"): self.assertIn(s, t)
def test_no_old_figures(self):
    for s in ("47 of 82", "61 of 78"): self.assertNotIn(s, visible_text("governance.html"))
def test_paper_contrast(self):
    v = css_vars()
    for fg in ("--ground", "--paper-muted"): self.assertGreaterEqual(contrast(v[fg], v["--ink"]), 4.5)
def test_links(self): self.assertIn(("governance.html", "Field note: Give every agent a mandate"), links())
```

- [ ] **Step 2: Run it** — `/factory issue <n>`. Expected: `merged`, or `needs-human` with a question on the pull request.
- [ ] **Step 3: Verify on main** — `git pull && bash factory/checks.sh`, exit 0. Compare the page with the mock at both widths, and check that the home page has changed only by the link.

---

### Task 3: Issue — Tokenmaxxing article ([issue 32](https://github.com/andrehold/delegion-site/issues/32))

**Files:** Create `tokenmaxxing.html`, `tests/test_tokenmaxxing.py`. Modify `styles.css`, `index.html` (`#return` only), `governance.html` (add `#more`).

**Interfaces:** Consumes `note_problems` and Task 2's styles and tokens. Produces `#more` on `governance.html`.

- [x] **Step 1: File the issue** — title "Field note: Tokenmaxxing", label `factory`.

Issue body:
> Build `tokenmaxxing.html` on the structure, styles and symbols of `governance.html`. Read `docs/superpowers/specs/2026-12-10-field-notes-design.md` first. Use this copy exactly; the visuals are described, and their drawing is yours.
>
> **Header.** Eyebrow "Field notes · Tokenmaxxing". H1 "Measure finished work, not tokens." Summary: "Tokenmaxxing means ranking or rewarding people by how many AI tokens they use. That measures spending. Here is what to measure instead, with the costs of 12 changes to this site." Then "André Holdschick · 3 min read".
> *Visual:* the receipt of one real change, pull request 16, "Swipe hint for phones": Intake Haiku, Spec Sonnet, Build Sonnet, Code review Haiku, UI review Haiku, Approval Opus; "1 round"; total "About $0.30"; "Estimate at API prices".
>
> **In short.** "Token counts show what you spent, not what you got." · "Use small models for routine steps and the strongest one for the final decision." · "Limit retries, because every round costs money."
> *Visual:* one small picture each.
>
> **01 The problem.** Lead: "Rank people by tokens, and you get more tokens." Text: "In April 2026, Fortune reported on a leaderboard, built by a Meta employee, that tracked the tokens used by more than 85,000 colleagues. It came down two days after the news broke." "Jellyfish, which sells engineering analytics, studied 12,000 developers in early 2026. The fifth who spent most used far more tokens, but merged only about twice as many changes. That doesn't prove the extra was wasted. It does show that a token count can't tell you what you got." Link "Fortune" and "Jellyfish" to the spec's URLs.
> *Visual:* a two-row leaderboard. "Top fifth by spend": $1,822 of tokens, 23 changes merged. "Bottom fifth": $3 of tokens, 11 changes merged. Bars to scale within each measure. Caption: "Average per developer, first quarter of 2026. Source: Jellyfish".
>
> **02 The rule.** Lead: "Match the model to the step, and limit the retries."
> *Visual:* the line's six steps, each with a bar for its model in three heights (Haiku, Sonnet, Opus), and a key: "Taller means a stronger, more expensive model".
> Rules: "Small for routine steps": "Intake and the reviews run on Haiku." · "Mid-size for the work": "The spec and the build run on Sonnet." · "Strongest for the final call": "Opus decides whether a change is ready." · "A limit on retries": "When the review rounds run out, the line stops and asks a person."
>
> **03 The evidence.** Lead: "On average, changes that needed more rounds cost more." Text: "The models stayed the same across these 12 changes to this site. What moved the cost was how often the work went round again. So the first saving to look for is a clearer request, before a cheaper model."
> *Visual:* four bars to scale from zero, "Average cost per change, by rounds needed": 1 round $0.32 (2 changes), 2 rounds $0.47 (4), 3 rounds $0.70 (4), 4 rounds $0.93 (2). Caption: "12 changes to one small website, estimated at API prices. The home page's “Under $1” is worked out differently: the monthly subscription divided by the changes shipped."
>
> **04 Where to start.** Lead: "Write a receipt for one result you already pay for."
> *Visual:* a blank receipt in the style of the blank mandate, titled "Your first receipt". 1 "The result": "Name one finished piece of work, not an activity." 2 "Steps and models": "Give each step the smallest model that does it well." 3 "Retry limit": "Decide how many rounds you pay for before a person steps in." 4 "Cost per finished result": "Divide the whole cost, retries included, by the results you kept."
>
> **More field notes.** On this page, a card linking to `governance.html`. On `governance.html`, add the section with a card linking here. Titles, topics and pictures as in the mock.
>
> - Title "Measure finished work, not tokens · Delegion". Description: "Why counting AI tokens misleads, and how to track cost per finished result instead."
> - In `index.html`, directly after the `.asof` line in `#return`, add `<p class="note-link"><a href="tokenmaxxing.html">Field note: Measure finished work, not tokens</a></p>`.
> - Add `tests/test_tokenmaxxing.py` with the tests below.
>
> Done when `bash factory/checks.sh` passes and the page has been checked in a browser at 1280 px and 375 px.

```python
P = "tokenmaxxing.html"
def test_structure(self): self.assertEqual(note_problems(P), [])
def test_definition_first(self): self.assertLess(visible_text(P).index("ranking or rewarding people"), visible_text(P).index("In short"))
def test_evidence(self):
    for s in ("$0.32", "$0.47", "$0.70", "$0.93", "12 changes", "estimated at API prices"): self.assertIn(s, section_text("evidence", P))
def test_sources(self):
    hrefs = [h for h, _ in links(P)]
    for h in ("https://jellyfish.co/blog/is-tokenmaxxing-cost-effective-new-data-from-jellyfish-explains/", "https://fortune.com/2026/04/09/meta-killed-employee-ai-token-dashboard/"): self.assertIn(h, hrefs)
def test_unverified_claims_absent(self):
    for s in ("5,000%", "210 billion", "New York Times", "Amazon", "Nature"): self.assertNotIn(s, visible_text(P))
def test_links(self):
    self.assertIn((P, "Field note: Measure finished work, not tokens"), links())
    self.assertIn(P, [h for h, _ in links("governance.html")])
    self.assertIn("governance.html", [h for h, _ in links(P)])
```

- [ ] **Step 2: Run it** — `/factory issue <n>`.
- [ ] **Step 3: Verify on main** — `git pull && bash factory/checks.sh`, exit 0. Check at both widths that bar lengths match their numbers.

---

### Task 4: Issue — Agentic process article ([issue 33](https://github.com/andrehold/delegion-site/issues/33))

**Files:** Create `agentic-process.html`, `tests/test_agentic_process.py`. Modify `styles.css`, `index.html` (`#pattern` only), `governance.html` and `tokenmaxxing.html` (`#more` only).

**Interfaces:** Consumes `note_problems`, Task 2's styles and tokens, and `#more` on both articles.

- [x] **Step 1: File the issue** — title "Field note: Agentic process", label `factory`.

Issue body:
> Build `agentic-process.html` on the structure, styles and symbols of `governance.html`. Read `docs/superpowers/specs/2026-12-10-field-notes-design.md` first. Use this copy exactly; the visuals are described, and their drawing is yours.
>
> **Header.** Eyebrow "Field notes · Agentic process". H1 "Give agents the rules your team already has." Summary: "You don't need a new organisation to work with AI agents. Start with the job descriptions, access rights and escalation paths you already use." Then "André Holdschick · 3 min read".
> *Visual:* a job description turning into an agent's profile, both for a reviewer. "Job description": "Reviews changes", "Sees the change and the request", "Can ask for rework". "Agent profile": "Role: reviewer", "Access: the change and its spec", "Decides: pass or send back".
>
> **In short.** "Start from a role you already have, not from a tool." · "Separate what an agent can access from what it can decide." · "Write down when it must stop and ask."
> *Visual:* one small picture each.
>
> **01 The problem.** Lead: "An agent outside your rules answers to nobody." Text: "It is tempting to set agents up beside the organisation, with their own access and no clear owner. The rules that protect the rest of the business then don't reach them." "They still need checking. In one 2026 benchmark, the two leading models completed fewer than 8% of 101 software assignments set in a simulated company." Link "benchmark" to SWE-CoWork.
> *Visual:* a small organisation of people inside a boundary marked "Your rules", with an agent outside it, connected to nobody.
>
> **02 The rule.** Lead: "Turn each rule you have into one the agent must follow." Text: "This mapping is my own, from running Delegion. Two sources helped sharpen it: a 2026 preprint that separates what an agent can access from what it can decide, and AWS guidance that every agent should have a written job description." Link "preprint" to Zhu and "AWS guidance" to AWS.
> *Visual:* five linked pairs, each with its example from this site. "Job description" → "One role, with its limits" ("Intake, builder, reviewer, approver"). "Access rights" → "What it may read, use and change" ("The checks and existing tests are protected"). "Signing authority" → "What it may decide" ("The approver merges, or asks a person"). "Four-eyes principle" → "Someone else reviews" ("The builder never reviews its own work"). "Escalation path" → "When it must stop" ("A written list of what always goes to a person"). On a phone, each pair stacks.
>
> **03 The evidence.** Lead: "Seven of 12 changes stopped because a written rule said so." Text: "On this site, new numbers, personal claims and legal text always go to a person. The approver applied that rule even when every check and review had passed. Some of those stops were for harmless sample numbers, so the rule also showed where it could be tighter."
> *Visual:* 12 lines, one per change: seven end at a person, labelled "Written rule"; one ends at a person, labelled "Review rounds ran out"; four end at a tick, labelled "Merged without a person". Caption: "12 changes to one small website, 9 Dec 2026".
>
> **04 Where to start.** Lead: "Translate one role you already have."
> *Visual:* a blank profile in the style of the blank mandate, titled "Your first agent profile". 1 "The role": "Take one task from a real job description." 2 "Access": "List what it needs to read, use and change, and nothing more." 3 "Decisions": "Say what it may decide, and what still needs a signature." 4 "Stop and ask": "Copy the escalation rules your team follows today."
>
> **More field notes.** Cards to the other two articles here, and a card to this one on both of them. Titles, topics and pictures as in the mock.
>
> - Title "Give agents the rules your team already has · Delegion". Description: "How to bring AI agents into an existing process, using the rules your organisation already has."
> - In `index.html`, at the end of the `.body` in `#pattern`, add `<p class="note-link"><a href="agentic-process.html">Field note: Give agents the rules your team already has</a></p>`.
> - Add `tests/test_agentic_process.py` with the tests below.
>
> Done when `bash factory/checks.sh` passes and the page has been checked in a browser at 1280 px and 375 px.

```python
P = "agentic-process.html"
def test_structure(self): self.assertEqual(note_problems(P), [])
def test_mapping(self):
    for s in ("Job description", "Access rights", "Signing authority", "Four-eyes principle", "Escalation path", "This mapping is my own"): self.assertIn(s, section_text("rule", P))
def test_evidence(self):
    for s in ("Seven of 12", "Written rule", "Review rounds ran out", "Merged without a person"): self.assertIn(s, section_text("evidence", P))
def test_sources(self):
    hrefs = [h for h, _ in links(P)]
    for h in ("https://arxiv.org/abs/2608.08516", "https://arxiv.org/abs/2611.20218", "https://docs.aws.amazon.com/wellarchitected/latest/agentic-ai-lens/agentops01-bp01.html"): self.assertIn(h, hrefs)
def test_links(self):
    self.assertIn((P, "Field note: Give agents the rules your team already has"), links())
    for other in ("governance.html", "tokenmaxxing.html"):
        self.assertIn(P, [h for h, _ in links(other)])
        self.assertIn(other, [h for h, _ in links(P)])
```

- [ ] **Step 2: Run it** — `/factory issue <n>`.
- [ ] **Step 3: Verify on main** — `git pull && bash factory/checks.sh`, exit 0. Follow every link between the four pages once.

---

## Not in this plan

One of the spec's open points still needs the owner: the README sentence about specs and reviews. The home-page claims are corrected in pull request 35, to be merged before Governance goes live.
