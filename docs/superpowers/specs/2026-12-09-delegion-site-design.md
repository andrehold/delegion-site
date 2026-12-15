# Delegion website — design

Date: 2026-12-09 · Status: draft for the owner's approval · This repo is public: keep this doc free of private detail.
Mockup canvas: https://claude.ai/artifact/FvFYtKjt2akuobSMSiS7Jh (artboard "Site B · Legion blue (chosen)")

## Intent

A one-page website for **Delegion**, the brand name of the software factory (a Claude Code plugin that takes a GitHub issue through intake → spec → build → checks → review → approval, one merged PR per issue).

A founder, CEO or CTO of a **scale-up or mid-sized company**, deciding who should lead AI, reads it in two minutes and comes away believing three things, each backed by a number or a fact:

1. This person delivers AI that works in production.
2. They run it safely: governed, measured, with people on the hard calls.
3. They run it lean: implementing AI should make a team more capable, not bigger.

Later the same site serves as a credential for AI consulting.

**Thesis (the spine of the page):** *AI should make your team more capable, not bigger.*

## Audience

Managers with some AI knowledge: founders, CEOs and CTOs of scale-ups and mid-sized companies, and the people who hire AI leaders for them. Not developers.

## Goals

- Show delivery, then safety, then return, then the person, in that order.
- Back every claim with a number from the real job records (below) or a fact the owner supplied.
- Build the site with Delegion itself, one issue per piece, and say so on the page.

## Non-goals (v1)

- Developer material: install steps, config, commands. The plugin README covers that.
- Blog (three articles were added later, see `2026-12-10-field-notes-design.md`), case-study pages, a German version, a CMS, analytics, a newsletter, a contact form.
- Live numbers. Figures are frozen with an "as of" date.
- Deployment. Hosting on delegion.de (Cloudflare free tier, the domain's nameservers pointed to Cloudflare) is a separate later step.

## Anti-goals (a failure even if it works)

- Reads as hype, or as a hobby GitHub project.
- Names the client projects or the owner's industry background.
- Frames AI as cutting people ("replaced a developer"). Frame it as leverage and capacity.
- Looks like OpenRouter (near-black with lime as the brand colour).
- Shows personal data the owner didn't choose to publish, or quotes from private documents.

## Constraints

- **German site owner.** An Impressum and a Datenschutzerklärung page are required. No requests to third-party hosts: fonts are self-hosted (no Google Fonts CDN), and there are no trackers, so no cookie banner is needed.
- **Static.** `index.html`, one stylesheet, font files and two legal pages. No build step, no framework, no JavaScript unless a section truly needs a few lines.
- **Quality.** Works at phone width (375 px), WCAG AA contrast, semantic HTML, total site weight under 300 KB including fonts.
- **Separate repo.** A new GitHub repo, `delegion-site`. The factory never runs on its own repo.
- **One issue at a time.** Every issue touches `index.html`, so issues run one after another (`/factory issue <n>`), never in parallel, to avoid merge conflicts.

## Approaches considered

| | Approach | Verdict |
|---|---|---|
| A | One static HTML page, dashboard-style hand-written CSS | **Chosen.** Smallest thing that does the job; nothing to maintain. |
| B | Astro site generator (components, EN/DE, room for case studies) | Rejected for now: a toolchain to maintain that only pays off with a German version or extra pages. Revisit then. |
| C | Built by Delegion itself, issue by issue | **Chosen on top of A.** The site proves the claim by existing. |

The owner picked A + C on 2026-12-09.

## Look (decided)

Direction "Legion blue" from the mockup.

**Site tokens**

| Token | Value | Use |
|---|---|---|
| ground | `#070b14` | page background |
| ink | `#eef2ff` | main text |
| muted | `#a3acc2` | secondary text, labels |
| line | `rgba(238,242,255,.12)` | dividers, borders |
| brand | `#5b8cff` | logo mark, highlighted words, buttons (button text `#070b14`) |

**Product visual** keeps the dashboard's own palette, unchanged: ground `#05090b`, panel `#0b1115`, line `rgba(250,250,255,.08)`, ink `#f3f5f7`, muted `#9aa3ab`, faint `#7a858d`, live `#c8ff00`, changes `#ffb547`, needs you `#ff8a7e`. Lime appears only inside the product visual, never as a site colour.

**Type:** Plus Jakarta Sans (400–800) for headings and body; JetBrains Mono (400–600) for numbers, labels and the board. Both are OFL-licensed and self-hosted as woff2, Latin subset.

**Logo:** the dashboard's delegation mark (one node handing work to two, a 24×24 stroke SVG) in brand blue, beside the wordmark "Delegion" at weight 800.

## Page structure and messages

Nav: logo · How it works · Downside protection · The return · About · **Get in touch** (button)

### 1. Hero
- Eyebrow: "An autonomous software team · built by André Holdschick"
- H1: "Delegate the **backlog.**" ("backlog." in brand blue)
- Sub: "Delegion is a line of eight AI agents that takes a request from an issue to reviewed, merged code. It stops and asks a person only when the call is theirs to make."
- Thesis line: "AI should make your team more capable, not bigger."
- CTAs: "See it run" (→ #how), "Get in touch" (→ #contact)
- Track record strip: **78** changes shipped in six weeks · **18 min** typical time from issue to merged code · **$20** a month to run it

### 2. How it works (`#how`)
- The line in plain words: intake (is it worth building, how risky is it) → spec → build → checks → review (code, security, UX and UI reviewers as the change needs) → approval → merged. Eight agents, one merged change per request.
- Visual: an HTML/CSS recreation of the dashboard board (seven columns: Intake, Spec, Build, Review, Approve, Needs you, Done) in the product palette, with generic sample cards, labelled "sample data". Mockup artboard "Dashboard as Delegion" is the reference. Not a screenshot.

### 3. Downside protection (`#control`)
- "Every agent gets a mandate: what it may do, and nothing more."
- Agents write; scripts decide. No agent merges its own work or edits the checks it is judged by.
- Only trusted people can file work; requests from outsiders are refused.
- Hard calls go to a person, like Toyota's andon cord.
- Numbers: reviewers sent **about 55%** (43 of 78) of merged changes back at least once; **about half** (40 of 78) merged without needing a person, and for the rest the line stopped and asked; every request is risk-rated at intake (11 high, 47 medium, 24 low).

### 4. The return (`#return`)
- **Under $0.50** per shipped change (about $30 of subscription over the period, across 78 changes).
- **18 minutes** typical time from issue to merged code; half land between 9 and 38 minutes.
- "The work we used to need a full-time developer for now runs on a $20 subscription."
- Track record: 82 taken on, 78 shipped, 1 rejected, 3 in progress (as of 8 Dec 2026).
- Vocabulary: mandate, track record, downside protection, return per change, rules fixed in advance. Never name the owner's industry.

### 5. The pattern beyond code (`#pattern`)
- The pattern: a narrow mandate per agent · rules fixed before the work starts · every decision logged · a person signs off the hard calls.
- The owner has applied it beyond software delivery: deciding which models go live, monitoring, testing, reporting and controlling. Describe this domain-neutrally.
- Close on the thesis: a lean team with leverage.

### 6. About (`#about`)
- Head of Data Science at a deep-tech company; leads a small team on purpose; has put agentic AI to work across five functions; owns business cases (investor rounds, R&D grants of about €320k, vendor selection, product strategy); was technical lead for a data and advisory platform in a regulated market.
- No quotes from private documents. Optional: a one-line testimonial from the managing director, if the owner obtains one. Optional photo slot.

### 7. Contact (`#contact`)
- An email (mailto) link and a LinkedIn link, shown as `[EMAIL]` and `[LINKEDIN URL]` placeholders until the owner supplies them. No form, so no form data to declare.

### Footer
- "This page was built by Delegion: 20 issues, 21 million tokens, with a person on the hard calls." The count is merged jobs as of 2026-12-15; the tokens are summed from the factory agents' transcripts (all token types, including cache reads). Both per the owner's decision on issue #49.
- Links to Impressum and Datenschutz; © 2026.

### Legal pages
- `impressum.html` and `datenschutz.html` in the same style, with clearly marked placeholders. The owner supplies the legal text; agents never write legal text.

## Where the numbers come from

Job records (`factory/jobs/*/job.json` and `decision.md`) in two private projects, jobs started 24 Oct – 8 Dec 2026:
- 82 jobs: 78 merged, 1 rejected, 3 in progress (1 needs-human, 1 approve, 1 build).
- Merged jobs where a reviewer asked for changes at least once: 43 of 78.
- Merged jobs where the line never stopped for a person: 40 of 78. The other 38 have a "needs a human" comment on the pull request. (Recounted 2026-12-10. The approver's final verdict, 61 APPROVE and 17 ESCALATE, isn't a measure of this: 21 of the 61 had stopped for a person earlier.)
- Rounds: 35 jobs needed one round, 47 needed two or more.
- Duration of merged jobs: median 18 min, quartiles 9 and 38 min.
- Intake risk: 11 high, 47 medium, 24 low.
- Cost: the owner runs it on a $20/month subscription. Per change it is published only as "Under $1 per shipped change" (subscription ÷ merged changes, about $0.38). The receipts and the calculator show API-price estimates instead, from rounded averages of the first 12 factory jobs. Tokens in k: Intake 75, Spec 55, Approval 125 (once each); Build 135, Code review 60, UI review 70, Security review 70 (per round; UI and security only when on). The security reviewer is assumed equal to the UI reviewer. Tokens = 255 + rounds x (195 + 70 if UI + 70 if security); cost = $0.10 + $0.20 x rounds. Example receipts: #14 ~520k tokens, ~$0.30; #17 ~1.1M tokens, ~$0.70; #18 ~930k tokens, ~$0.50. "Under $1" is subscription cost divided by changes, a different basis from these estimates.

This site's own job records, the 12 changes Delegion made on 9 Dec 2026 (pull requests 8–14, 16, 23–25 and 27):

| Figure | Value |
|---|---|
| Sent back by a reviewer at least once | 8 of 12 |
| Failed an automatic check | 0 of 12 |
| Stopped for a person at least once | 8 of 12 |
| … because of a written "Always escalate" rule | 7 of 12 |
| Merged with no person involved | 4 of 12 |
| Cost per change, API-price estimate | $0.28 to $1.05, median $0.57 |
| Average cost by rounds needed (1 / 2 / 3 / 4) | $0.32 / $0.47 / $0.70 / $0.93 (2, 4, 4 and 2 changes) |
- Footer: 20 merged jobs and about 21 million tokens. Source: owner decision on issue #49, figures as of 2026-12-15 (agent transcripts are not in the repo).

Any number on the page that isn't in this list goes to a person.

## Building it with Delegion

**Setup, done by hand before any issue runs:**
1. Create the public GitHub repo `andrehold/delegion-site`.
2. First commit: this design doc at `docs/superpowers/specs/2026-12-09-delegion-site-design.md`, a short README, a stub `index.html`, and the self-hosted font files.
3. Run `/factory init`, then edit what it drafts:
   - `factory/checks.sh` (protected: agents can't change it). Python 3 standard library only. It must pass on the stub:
     - every `.html` file parses with balanced tags;
     - no `<link>`, `<script>`, `<img>`, `@font-face` or `url()` points at another host (outbound `<a href>` and `mailto:` links are fine);
     - every `href="#id"` has a matching `id`;
     - the site's files total under 300 KB.
   - `factory/project.md`: scope (a static one-page site), surfaces (ui; security only for the no-third-party rule), UI conventions (the tokens above), and what always goes to a person: legal pages, anything naming clients, employers or a finance background, and any number not in this doc.
4. File the issues from the implementation plan and run them one at a time.

**Last step, by hand:** fill in the footer's "built by Delegion" numbers from the repo's own job records.

The issue breakdown is the implementation plan, the next step after this doc is approved.

## Decided by the owner (2026-12-09)

- The repo is **public**, so anyone can check the issues, design docs and merged PRs behind the site.
- The site shows the **full name**, André Holdschick.
- Contact is **email and LinkedIn**; no form.
- The legal pages are built with **placeholders**; the owner supplies the text before launch.

## Still open (none blocks the build)

- The email address and LinkedIn URL.
- A photo for About, if any.
- A one-line testimonial from the managing director, if the owner asks for one.
- The Impressum and Datenschutz text.

## Left to the builder

Exact wording within the messages above, spacing and rhythm, responsive behaviour, the board recreation's sample cards, and minor visual decisions consistent with the tokens.
