# Delegion site Implementation Plan

> **For agentic workers:** Task 1 and Task 9 are done by hand in a Claude session. Tasks 2–8 are GitHub issues built by Delegion (the factory), one at a time, with `/factory issue <n>` in a session opened in the `delegion-site` repo. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** A public, one-page static site for Delegion, built by Delegion itself, that shows a scale-up or mid-sized company that its author delivers AI that works, runs it safely, and runs it lean.

**Architecture:** One `index.html` with seven sections, one `styles.css` holding the design tokens, self-hosted woff2 fonts, and two legal pages. There is no build step and no framework. Setup locks generic checks (`checks/`) and shared test helpers (`tests/helpers.py`) behind protected paths. Each issue then adds its own new test file and fills one section.

**Tech Stack:** HTML, CSS, Python 3 standard library (checks and tests: `html.parser`, `unittest`), GitHub + the factory plugin.

**Spec:** `docs/superpowers/specs/2026-12-09-delegion-site-design.md`

## Global Constraints

- Site tokens: ground `#070b14`, ink `#eef2ff`, muted `#a3acc2`, line `rgba(238,242,255,.12)`, brand `#5b8cff`, button text on brand `#070b14`.
- Product visual tokens: ground `#05090b`, panel `#0b1115`, line `rgba(250,250,255,.08)`, ink `#f3f5f7`, muted `#9aa3ab`, faint `#7a858d`, live `#c8ff00`, changes `#ffb547`, needs you `#ff8a7e`. Lime only inside the product visual.
- Fonts: Plus Jakarta Sans 400–800 (headings, body), JetBrains Mono 400–600 (numbers, labels, board). Self-hosted woff2 in `fonts/`, `font-display: swap`, system fallbacks.
- No requests to other hosts: no CDN, no Google Fonts link, no trackers, no embeds. Outbound `<a href>` and `mailto:` links are fine.
- Static only: `index.html`, `styles.css`, `fonts/`, `impressum.html`, `datenschutz.html`. No JavaScript unless a section truly needs a few lines.
- Works at 375 px width; WCAG AA contrast; semantic HTML; served files under 300 KB in total.
- English. Figures are "as of 8 Dec 2026".
- Copy: never name the client projects or the owner's industry; frame AI as leverage and capacity, never as replacing people; no quotes from private documents.
- Agents never write legal text: legal pages hold marked placeholders.
- Placeholders are always in square brackets (`[EMAIL]`), so `grep -n '\[' *.html` finds every one before launch.
- Issues run one at a time; never two in flight.
- Section ids, fixed for all tasks: `top`, `how`, `control`, `return`, `pattern`, `about`, `contact`.

## Review Focus

1. **Phone width (375 px):** the nav wraps instead of overflowing, and the board visual scrolls sideways inside its own box instead of pushing the page wide. Pinned in Task 2 (`test_nav_wraps`) and Task 4 (`test_board_scrolls_in_its_box`).
2. **Keyboard users:** every link and button shows a visible focus ring, and a skip link reaches the content. Pinned in Task 2 (`test_focus_visible`, `test_skip_link`).
3. **Contrast:** muted text and brand-blue text stay readable on the dark ground. Pinned in Task 2 (`test_contrast_aa`).
4. **Fonts missing or slow:** text renders at once in a fallback font. Pinned in Task 2 (`test_fonts_self_hosted`).
5. **Placeholders going live unnoticed:** every placeholder is bracketed and findable. Pinned in Task 2 (`test_legal_placeholders`) and Task 8 (`test_contact_placeholders`).

---

### Task 1: Repo setup (by hand, in this session)

**Files:**
- Create: `README.md`, `.gitignore`, `index.html` (stub), `docs/superpowers/specs/2026-12-09-delegion-site-design.md`, `docs/superpowers/plans/2026-12-09-delegion-site.md` (this plan)
- Create: `fonts/plus-jakarta-sans-latin.woff2`, `fonts/jetbrains-mono-latin.woff2`, `fonts/OFL-PlusJakartaSans.txt`, `fonts/OFL-JetBrainsMono.txt`
- Create: `checks/site_checks.py`, `tests/helpers.py`, `tests/test_site_checks.py`, `tests/test_helpers.py`
- Create via `factory-init`, then edit: `factory/config.json`, `factory/checks.sh`, `factory/project.md`

**Interfaces:**
- Produces, in `checks/site_checks.py`:
  - `served_files(root: Path) -> list[Path]`: `*.html` and `*.css` at the root, plus everything in `fonts/`.
  - `wellformed(html: str) -> list[str]`: one error per unclosed or mismatched non-void tag.
  - `third_party(text: str) -> list[str]`: one error per `http(s)://` or `//` URL in `<link href>`, `<script src>`, `<img src>`, `<source src>`, `<iframe src>`, CSS `url()` or `@import`.
  - `anchors(html: str, root: Path) -> list[str]`: errors for `href="#x"` with no `id="x"`, and for relative hrefs (no scheme, not `#`, not `mailto:`) whose file is missing under `root`.
  - `total_kb(root: Path) -> float`
  - `main(argv: list[str]) -> int`: runs all checks on `argv[0]` (default `.`), prints each error, returns 1 on any error or if `total_kb > 300`.
- Produces, in `tests/helpers.py`, all reading `index.html` / `styles.css` relative to the repo root by default:
  - `visible_text(path: str = "index.html") -> str`: text outside `<script>`/`<style>`, whitespace collapsed to single spaces.
  - `section_text(section_id: str, path: str = "index.html") -> str`: visible text of the element with that id.
  - `ids(path: str = "index.html") -> set[str]`
  - `links(path: str = "index.html") -> list[tuple[str, str]]`: `(href, visible text)` per `<a>`.
  - `count(tag: str, path: str = "index.html") -> int`
  - `css(path: str = "styles.css") -> str`
  - `css_vars(path: str = "styles.css") -> dict[str, str]`: custom properties declared in `:root`, values stripped.
  - `contrast(fg: str, bg: str) -> float`: WCAG 2.x contrast ratio of two `#rrggbb` colours.

- [ ] **Step 1: Ask the owner's permission to download the fonts**

State the files and sources: Plus Jakarta Sans and JetBrains Mono latin woff2 (variable weight) from `fonts.gstatic.com` via the Google Fonts css2 API (about 30–60 KB each), plus their OFL license texts from `github.com/google/fonts`. Proceed only on a yes.

- [ ] **Step 2: Create the folder and first files**

`~/Desktop/delegion-site`, `git init -b main`. Copy the design doc and this plan into `docs/superpowers/`. Download the fonts into `fonts/`. Write the stub `index.html`: `<html lang="en">`, charset and viewport meta, `<title>Delegion</title>`, one `<main><h1>Delegion</h1></main>`. Write `.gitignore` (`__pycache__/`). Write `README.md`: what the site is, that Delegion builds it issue by issue, how to run the checks, and the pre-launch checklist (`grep -n '\[' *.html` finds no placeholders; legal text in place; footer numbers filled).

- [ ] **Step 3: Write the failing tests for the checks and helpers**

`tests/test_site_checks.py`:
```python
def test_unclosed_div_flagged(self): assert wellformed("<div><p>x</p>")
def test_void_tags_ok(self): assert not wellformed('<p>a<br><img src="a.png" alt=""></p>')
def test_google_fonts_link_flagged(self): assert third_party('<link rel="stylesheet" href="https://fonts.googleapis.com/css2">')
def test_css_url_to_other_host_flagged(self): assert third_party("@font-face{src:url(//cdn.example.com/f.woff2)}")
def test_outbound_anchor_ok(self): assert not third_party('<a href="https://www.linkedin.com/">x</a>')
def test_missing_anchor_flagged(self): assert anchors('<a href="#how">x</a>', Path("."))
def test_existing_anchor_ok(self): assert not anchors('<a href="#how">x</a><section id="how"></section>', Path("."))
def test_missing_local_file_flagged(self): assert anchors('<a href="nope.html">x</a>', tmp_dir)
```
`tests/test_helpers.py`:
```python
def test_contrast_black_white(self): assert round(contrast("#000000", "#ffffff"), 1) == 21.0
def test_section_text(self): # temp file with <section id="a"><h2>Hi</h2> <p>there</p></section>
    assert section_text("a", tmp) == "Hi there"
def test_css_vars(self): # temp css ":root{ --brand: #5b8cff; }"
    assert css_vars(tmp)["--brand"] == "#5b8cff"
```

- [ ] **Step 4: Run them to make sure they fail**

Run: `python3 -m unittest discover -s tests -v`
Expected: errors with `ModuleNotFoundError` for `site_checks` / `helpers`.

- [ ] **Step 5: Implement `checks/site_checks.py` and `tests/helpers.py`**

Both use only `html.parser`, `re`, `pathlib`. `wellformed` is a tag stack that ignores the HTML void elements (`area base br col embed hr img input link meta source track wbr`). The tests import the checks with `sys.path.insert(0, "checks")`.

- [ ] **Step 6: Run checks and tests and make sure they pass**

Run: `python3 checks/site_checks.py . && python3 -m unittest discover -s tests -v`
Expected: no errors printed, all tests `ok`.

- [ ] **Step 7: Commit**

```bash
git add -A
git commit -m "chore: design doc, plan, fonts, checks and test helpers"
```

- [ ] **Step 8: Create the public GitHub repo and push**

Run: `gh repo create andrehold/delegion-site --public --source . --push --description "Delegion's own website, built by Delegion"`
Expected: the repo URL is printed and `main` is pushed.

- [ ] **Step 9: Set up the factory**

Run `factory-init` in the repo, then replace what it drafts:
- `factory/config.json`: `{"base_branch": "main", "concurrency": 1, "protected_paths": ["checks/*", "tests/*"]}`
- `factory/checks.sh` body: `python3 checks/site_checks.py . && python3 -m unittest discover -s tests`
- `factory/project.md`:
  - **Scope:** the static one-page site in the spec; anything else is out of scope.
  - **Risk:** low = copy or style tweaks; medium = a new section; high = legal pages or personal claims.
  - **Surfaces:** `ui` (all `.html`, `styles.css`) and `security` (the no-third-party rule).
  - **Users:** the spec's audience.
  - **UI conventions:** the Global Constraints above.
  - **Always escalate:** legal pages; anything naming clients, employers or the owner's background; any number not listed in the spec's "Where the numbers come from".
  - **Tests and checks:** the two commands above; new tests go in new files `tests/test_<section>.py`, using `tests/helpers.py`.

- [ ] **Step 10: Verify on a clean checkout, then commit and push**

Run: `bash factory/checks.sh`
Expected: exit 0.

```bash
git add -A
git commit -m "chore: set up the factory"
git push
```

---

### Task 2: Issue 1 — page skeleton, tokens, fonts and legal pages

**Files:**
- Modify: `index.html`
- Create: `styles.css`, `impressum.html`, `datenschutz.html`, `tests/test_skeleton.py`

**Interfaces:**
- Consumes: `tests/helpers.py` (Task 1).
- Produces:
  - In `styles.css` `:root`: `--ground`, `--ink`, `--muted`, `--line`, `--brand`, `--brand-ink`, and the product tokens `--p-ground`, `--p-panel`, `--p-line`, `--p-ink`, `--p-muted`, `--p-faint`, `--p-live`, `--p-changes`, `--p-human`, plus `--sans` and `--mono`.
  - In `index.html`: nav, then `<main>` holding seven empty sections with ids `top`, `how`, `control`, `return`, `pattern`, `about`, `contact`, each but `top` with its final `<h2>`, then the footer.

- [ ] **Step 1: File the issue**

Run: `gh issue create --label factory --title "Page skeleton, design tokens, fonts and legal pages" --body-file <body>`

Issue body:
> Build the page frame the other sections fill in. Read `docs/superpowers/specs/2026-12-09-delegion-site-design.md` first (Look, Page structure, Legal pages).
>
> - `styles.css`: the site and product tokens from the spec as `:root` custom properties, using the names `--ground --ink --muted --line --brand --brand-ink --p-ground --p-panel --p-line --p-ink --p-muted --p-faint --p-live --p-changes --p-human --sans --mono`. `@font-face` for `fonts/plus-jakarta-sans-latin.woff2` (weights 400–800) and `fonts/jetbrains-mono-latin.woff2` (400–600) with `font-display: swap`. Base typography, a `:focus-visible` ring in brand blue, and a nav that wraps (`flex-wrap: wrap`).
> - `index.html`: a skip link to `#top`; a nav with the logo (the delegation mark: three 2.5-radius circles at (12,5), (5,19), (19,19) joined by `M12 7.5v4.5M12 12H5v4.5M12 12h7v4.5`, 24×24, stroke brand blue) and the wordmark "Delegion"; nav links How it works → `#how`, Downside protection → `#control`, The return → `#return`, About → `#about`, and a "Get in touch" button → `#contact`. Then `<main>` with empty sections `top`, `how`, `control`, `return`, `pattern`, `about`, `contact`, each but `top` holding its `<h2>`: "How it works", "Downside protection", "The return", "The pattern beyond code", "About", "Get in touch". Footer: "This page was built by Delegion: [N] issues, [N] minutes, merged by the line.", links to `impressum.html` (Impressum) and `datenschutz.html` (Datenschutz), "© 2026 André Holdschick".
> - `impressum.html`, `datenschutz.html`: same head, nav and footer; one `<h1>` and the placeholder `[IMPRESSUM TEXT — supplied by the owner]` / `[DATENSCHUTZ TEXT — supplied by the owner]`. Never write legal text.
> - New test file `tests/test_skeleton.py` with the tests below.
>
> Done when `bash factory/checks.sh` passes.

`tests/test_skeleton.py`:
```python
def test_sections_exist(self): assert {"top","how","control","return","pattern","about","contact"} <= ids()
def test_nav_links(self):
    for pair in [("#how","How it works"),("#control","Downside protection"),("#return","The return"),("#about","About"),("#contact","Get in touch")]:
        assert pair in links()
def test_skip_link(self): assert links()[0][0] == "#top"
def test_tokens(self):
    v = css_vars()
    assert (v["--ground"], v["--ink"], v["--muted"], v["--brand"], v["--brand-ink"]) == ("#070b14","#eef2ff","#a3acc2","#5b8cff","#070b14")
    assert v["--p-live"] == "#c8ff00"
def test_contrast_aa(self):
    v = css_vars()
    for fg in ("--ink","--muted","--brand"): assert contrast(v[fg], v["--ground"]) >= 4.5
    assert contrast(v["--brand-ink"], v["--brand"]) >= 4.5
def test_fonts_self_hosted(self):
    c = css(); assert c.count("@font-face") >= 2 and "url(fonts/" in c.replace('"',"").replace("'","") and "font-display: swap" in c
def test_focus_visible(self): assert ":focus-visible" in css()
def test_nav_wraps(self): assert "flex-wrap: wrap" in css()
def test_one_h1(self): assert count("h1") <= 1
def test_legal_placeholders(self):
    assert "[IMPRESSUM TEXT" in visible_text("impressum.html") and "[DATENSCHUTZ TEXT" in visible_text("datenschutz.html")
    assert ("impressum.html","Impressum") in links() and ("datenschutz.html","Datenschutz") in links()
def test_footer(self): assert "This page was built by Delegion" in visible_text()
```

- [ ] **Step 2: Run it**

In a Claude session opened in `~/Desktop/delegion-site`: `/factory issue <n>`
Expected: the job ends `merged`, or `needs-human` with a question on the PR.

- [ ] **Step 3: Verify on main**

Run: `git pull && bash factory/checks.sh`
Expected: exit 0; `tests/test_skeleton.py` runs and passes.

---

### Task 3: Issue 2 — hero

**Files:** Modify `index.html` (section `top`), `styles.css`. Create `tests/test_hero.py`.

**Interfaces:** Consumes the section `top`, the tokens and the helpers. Produces the page's only `<h1>`.

- [ ] **Step 1: File the issue** — title "Hero: Delegate the backlog", label `factory`.

Issue body:
> Fill section `#top` as the spec's "1. Hero" says, with exactly this copy:
> - Eyebrow (mono, uppercase): "An autonomous software team · built by André Holdschick"
> - `<h1>`: "Delegate the backlog." with "backlog." in `var(--brand)`
> - Sub: "Delegion is a line of eight AI agents that takes a request from an issue to reviewed, merged code. It stops and asks a person only when the call is theirs to make."
> - Thesis line, set apart: "AI should make your team more capable, not bigger."
> - Buttons: "See it run" → `#how` (brand background, `--brand-ink` text), "Get in touch" → `#contact` (text link)
> - Track record strip (big mono numbers, muted labels): "78" / "changes shipped in six weeks"; "18 min" / "typical time from issue to merged code"; "$20" / "a month to run it"
>
> New test file `tests/test_hero.py` with the tests below. Done when `bash factory/checks.sh` passes.

`tests/test_hero.py`:
```python
def test_h1(self): assert count("h1") == 1 and "Delegate the backlog." in section_text("top")
def test_copy(self):
    t = section_text("top")
    for s in ["An autonomous software team · built by André Holdschick", "eight AI agents", "AI should make your team more capable, not bigger."]:
        assert s in t
def test_track_record(self):
    t = section_text("top")
    for s in ["78", "changes shipped in six weeks", "18 min", "typical time from issue to merged code", "$20", "a month to run it"]:
        assert s in t
def test_ctas(self): assert ("#how", "See it run") in links() and ("#contact", "Get in touch") in links()
```

- [ ] **Step 2: Run it** — `/factory issue <n>`; expected `merged` or `needs-human`.
- [ ] **Step 3: Verify on main** — `git pull && bash factory/checks.sh`, exit 0.

---

### Task 4: Issue 3 — how it works, with the board visual

**Files:** Modify `index.html` (section `how`), `styles.css`. Create `tests/test_how.py`.

**Interfaces:** Consumes the product tokens `--p-*` and `--mono`. Produces the CSS class `.board-scroll` (the board's scroll box).

- [ ] **Step 1: File the issue** — title "How it works: the line and the board", label `factory`.

Issue body:
> Fill section `#how` as the spec's "2. How it works" says.
> - One short paragraph: a request goes in, eight agents pass it along (intake, spec, build, checks, review, approval), one reviewed change comes out. Name the stages in that order. Plain words for managers.
> - Below it, an HTML/CSS recreation of the factory dashboard's board in the product tokens (`--p-*`): seven columns "Intake", "Spec", "Build", "Review", "Approve", "Needs you", "Done", with 1–3 generic sample cards each (an issue number, a short title, a mono meta line). Cards in Build, Review and Approve show a lime live dot; one card in Review is flagged "changes" in `--p-changes`; the "Needs you" card has a `--p-human` border. A caption "sample data". No screenshot, no image.
> - Wrap the board in `<div class="board-scroll">` with `overflow-x: auto`, so at 375 px it scrolls inside its box and the page never scrolls sideways.
> - If you animate the live dot, stop the animation under `prefers-reduced-motion: reduce`.
> - No real issue titles and no client or industry wording in sample cards.
>
> New test file `tests/test_how.py` with the tests below. Done when `bash factory/checks.sh` passes.

`tests/test_how.py`:
```python
def test_stages_named(self):
    t = section_text("how").lower()
    for s in ["intake", "spec", "build", "check", "review", "approv"]: assert s in t
def test_board_columns(self):
    t = section_text("how")
    for col in ["Intake","Spec","Build","Review","Approve","Needs you","Done","sample data"]: assert col in t
def test_board_scrolls_in_its_box(self):
    assert 'class="board-scroll"' in (ROOT / "index.html").read_text()
    assert re.search(r"\.board-scroll\s*\{[^}]*overflow-x:\s*auto", css())
def test_reduced_motion(self):
    if "@keyframes" in css(): assert "prefers-reduced-motion" in css()
```

- [ ] **Step 2: Run it** — `/factory issue <n>`.
- [ ] **Step 3: Verify on main** — `git pull && bash factory/checks.sh`, exit 0.

---

### Task 5: Issue 4 — downside protection

**Files:** Modify `index.html` (section `control`), `styles.css`. Create `tests/test_control.py`.

- [ ] **Step 1: File the issue** — title "Downside protection", label `factory`.

Issue body:
> Fill section `#control` as the spec's "3. Downside protection" says. Lead line: "Every agent gets a mandate: what it may do, and nothing more." Then three short points: agents write, scripts decide (no agent merges its own work or edits the checks it is judged by); only trusted people can file work (requests from outsiders are refused); hard calls go to a person, like Toyota's andon cord. Then the numbers, as stated in the spec: reviewers sent 57% of changes back at least once; 78% (61 of 78) merged on the line's own approval, the rest signed off by a person; every request is risk-rated at intake (11 high, 47 medium, 24 low).
>
> New test file `tests/test_control.py` with the tests below. Done when `bash factory/checks.sh` passes.

`tests/test_control.py`:
```python
def test_mandate(self): assert "Every agent gets a mandate: what it may do, and nothing more." in section_text("control")
def test_rules(self):
    t = section_text("control").lower()
    for s in ["its own work", "checks", "trusted", "andon"]: assert s in t
def test_numbers(self):
    t = section_text("control")
    for s in ["57%", "78%", "61 of 78", "11 high", "47 medium", "24 low"]: assert s in t
```

- [ ] **Step 2: Run it** — `/factory issue <n>`.
- [ ] **Step 3: Verify on main** — `git pull && bash factory/checks.sh`, exit 0.

---

### Task 6: Issue 5 — the return

**Files:** Modify `index.html` (section `return`), `styles.css`. Create `tests/test_return.py`.

- [ ] **Step 1: File the issue** — title "The return", label `factory`.

Issue body:
> Fill section `#return` as the spec's "4. The return" says: a short, number-led section in the voice of someone who measures a return.
> - "Under $0.50" per shipped change (about $30 of subscription over the period, across 78 changes).
> - "18 min" typical time from issue to merged code; "half land between 9 and 38 minutes".
> - The line: "The work we used to need a full-time developer for now runs on a $20 subscription."
> - Track record: 82 taken on, 78 shipped, 1 rejected, 3 in progress, "as of 8 Dec 2026".
> Frame it as leverage. Never say a person was replaced, and never name an industry.
>
> New test file `tests/test_return.py` with the tests below. Done when `bash factory/checks.sh` passes.

`tests/test_return.py`:
```python
def test_numbers(self):
    t = section_text("return")
    for s in ["Under $0.50", "18 min", "between 9 and 38 minutes", "82", "78", "1 rejected", "3 in progress", "as of 8 Dec 2026"]: assert s in t
def test_capacity_line(self):
    assert "The work we used to need a full-time developer for now runs on a $20 subscription." in section_text("return")
def test_no_replacement_framing(self):
    t = visible_text().lower()
    for s in ["replaced a", "replace a developer", "replace people", "fewer people", "headcount cut"]: assert s not in t
```

- [ ] **Step 2: Run it** — `/factory issue <n>`.
- [ ] **Step 3: Verify on main** — `git pull && bash factory/checks.sh`, exit 0.

---

### Task 7: Issue 6 — the pattern beyond code

**Files:** Modify `index.html` (section `pattern`), `styles.css`. Create `tests/test_pattern.py`.

- [ ] **Step 1: File the issue** — title "The pattern beyond code", label `factory`.

Issue body:
> Fill section `#pattern` as the spec's "5. The pattern beyond code" says. Show the pattern as four steps: a narrow mandate per agent; rules fixed before the work starts; every decision logged; a person signs off before anything goes live. Then one paragraph: the same pattern already runs beyond software delivery, in deciding which models go live, monitoring, testing, and reporting and controlling. Keep it domain-neutral. Close on the thesis: "AI should make your team more capable, not bigger."
>
> New test file `tests/test_pattern.py` with the tests below. Done when `bash factory/checks.sh` passes.

`tests/test_pattern.py`:
```python
def test_four_steps(self):
    t = section_text("pattern").lower()
    for s in ["mandate", "rules fixed", "logged", "signs off"]: assert s in t
def test_beyond_code(self):
    t = section_text("pattern").lower()
    for s in ["go live", "monitoring", "testing", "reporting"]: assert s in t
def test_thesis(self): assert "more capable, not bigger" in section_text("pattern")
```

- [ ] **Step 2: Run it** — `/factory issue <n>`.
- [ ] **Step 3: Verify on main** — `git pull && bash factory/checks.sh`, exit 0.

---

### Task 8: Issue 7 — about and contact

**Files:** Modify `index.html` (sections `about`, `contact`), `styles.css`. Create `tests/test_about.py`.

- [ ] **Step 1: File the issue** — title "About and contact", label `factory`.

Issue body:
> Fill `#about` and `#contact` as the spec's "6. About" and "7. Contact" say.
> - About, first person, three or four sentences: André Holdschick, Head of Data Science at a deep-tech company; leads a small team on purpose; has put agentic AI to work across five functions; owns business cases (investor rounds, R&D grants of about €320k, vendor selection, product strategy); was technical lead for a data and advisory platform in a regulated market. Builds it, governs it, owns the business case. No employer names, no industry names, no quotes.
> - Contact: a short line inviting a conversation, then two links: text `[EMAIL]` with href `mailto:`, and text `[LINKEDIN URL]` with href `https://www.linkedin.com/`. The owner fills these in later. No form.
>
> New test file `tests/test_about.py` with the tests below. Done when `bash factory/checks.sh` passes.

`tests/test_about.py`:
```python
def test_about(self):
    t = section_text("about")
    for s in ["André Holdschick", "Head of Data Science", "€320k", "five"]: assert s in t
def test_contact_placeholders(self):
    l = links()
    assert any(h.startswith("mailto:") and x == "[EMAIL]" for h, x in l)
    assert any(h.startswith("https://www.linkedin.com/") and x == "[LINKEDIN URL]" for h, x in l)
def test_no_form(self): assert count("form") == 0
```

- [ ] **Step 2: Run it** — `/factory issue <n>`.
- [ ] **Step 3: Verify on main** — `git pull && bash factory/checks.sh`, exit 0.

---

### Task 9: Footer numbers (by hand, after the last merge)

**Files:** Modify `index.html` (footer only).

- [ ] **Step 1: Count the site's own jobs**

Run from `~/Desktop/delegion-site`: `python3 -c` over `factory/jobs/*/job.json` to print the number of merged jobs and the sum of their `ended − started` in minutes.

- [ ] **Step 2: Replace the two `[N]` in the footer with those numbers**

- [ ] **Step 3: Verify, commit and push**

Run: `bash factory/checks.sh` (exit 0) and `grep -n '\[N\]' index.html` (no output).

```bash
git commit -am "docs: footer numbers from the site's own build"
git push
```
