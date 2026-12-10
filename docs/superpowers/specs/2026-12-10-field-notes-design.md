# Field notes — design

Date: 2026-12-10 · Status: approved by the owner 2026-12-10 · This repo is public: keep this doc free of private detail.
Visual reference: [2026-12-10-field-notes-mock.html](2026-12-10-field-notes-mock.html) (the Governance article; open it in a browser)
Builds on: [2026-12-09-delegion-site-design.md](2026-12-09-delegion-site-design.md), whose audience, tokens, copy rules and constraints all still apply.

## Intent

The owner wants to publish some of what they know on the site. Three articles, one fixed page structure, a strong visual in every part. A founder, CEO or CTO reads one in a few minutes and can see how the owner thinks, not only what Delegion does.

## Goals

- Three articles: **Governance**, **Tokenmaxxing**, **Agentic process**.
- The same parts in the same order in every article.
- A strong visual in **every** part. An article with a text-only part isn't finished.

## Non-goals

- A knowledge center, blog index, dates, tags, search, RSS, newsletter or CMS. Revisit an index page at five or six articles.
- Ranking in search. That would need many more articles and probably a German version.
- Generic AI explainers. Each article says something from the owner's own practice.

## Anti-goals

- Decoration: a visual that could be swapped into another article without anyone noticing.
- Drawn numbers that aren't real, or sample data not labelled as such.
- An outside claim nobody has read at its source.

## Approaches

| | Approach | Trade-off | Verdict |
|---|---|---|---|
| A | One hand-written HTML page per article, styles shared in `styles.css` | The nav and footer are copied into each page, as the legal pages already do | **Chosen.** No build step, and the existing checks cover it |
| B | A site generator (Astro) with an article template | Removes the copying, adds a toolchain to maintain | Not worth it for three pages |
| C | Longer sections on the home page | No new pages, but breaks the two-minute read | Works against the home page's purpose |

The owner approved the page structure and asked for the visuals. Approach A was approved with this doc.

## The page

| Part | What it says | Type of visual |
|---|---|---|
| Header | Topic, a claim as the title, a short summary, author, reading time | The idea as one object |
| In short | Three takeaways | One small picture each |
| 01 The problem | What goes wrong without this | The failure, drawn |
| 02 The rule | The approach, then up to four named rules | How it works instead |
| 03 The evidence | One claim backed by real numbers | The numbers, drawn large |
| 04 Where to start | What the reader can do | A blank version of the header object, to fill in |
| More field notes | Links to the other published articles | One small picture per article |

The home page's contact block and footer follow.

**Shared symbols:** blue ring = agent, blue square with a tick = script, white disc = person. They mean the same thing in every drawing. Process diagrams carry a key.

**Drawing rules:** inline SVG or HTML and CSS, in the site palette. No images, no JavaScript. Lime stays inside the product visual on the home page. A diagram whose labels would be too small on a phone gets a separate tall version. A visual that carries information has a text alternative; one that only repeats the text beside it is hidden from screen readers.

## The articles

Titles and wording are drafts for the owner to correct. The Governance text is in the mock.

**What each one is for**

- **Governance:** show that agents can be given real work under control.
- **Tokenmaxxing:** show awareness of what AI costs and where it can be optimised (owner's goal).
- **Agentic process:** show how agents can join an existing process using the organisation's existing rules and frameworks (owner's goal).

| Part | Governance | Tokenmaxxing | Agentic process |
|---|---|---|---|
| File | `governance.html` | `tokenmaxxing.html` | `agentic-process.html` |
| Title | Give every agent a mandate. | Measure finished work, not tokens. | Give agents the rules your team already has. |
| Header object | A filled-in mandate | The receipt of one real change | A job description turning into an agent's profile |
| The problem | One agent builds, reviews and releases in a closed loop | A leaderboard that ranks people by tokens used | Agents placed beside the organisation, outside its rules |
| The rule | The line, with "sent back" and the person | Each step with its model: small for routine steps, strongest for approval, and a limit on retries | The mapping below, drawn as pairs |
| The evidence | 8 of 12 sent back by a reviewer; 8 of 12 stopped for a person | Cost by number of rounds, from $0.32 to $0.93 | 7 of 12 stopped because a written rule said so |
| Where to start | A blank mandate | A blank receipt: step, model, retry limit, cost per finished result | A blank mapping for one role the reader already has |
| Linked from | Downside protection | The return | The pattern beyond code |

**Tokenmaxxing** means rewarding or ranking people by how many AI tokens they use. The article argues against it and for cost per finished result.

**The mapping in Agentic process.** This is the owner's own pattern, shown with examples from this repo. It is not presented as an established framework: no source checked sets out the whole mapping.

| The organisation already has | The agent gets | In this repo |
|---|---|---|
| Job description | One role, with its limits | Intake, builder, reviewer, approver |
| Access rights | What it may read, use and change | Protected paths: `checks/*`, `tests/*` |
| Signing authority | What it may decide | The approver merges, or passes the decision to a person |
| Four-eyes principle | Someone else reviews | The builder never reviews its own work |
| Escalation path | When it must stop | "Always escalate" in `factory/project.md` |

## Evidence from this repo

The 12 changes Delegion made to this site on 9 Dec 2026 (pull requests 8–14, 16, 23–25 and 27), counted from the job records. Two styling pull requests made by hand (17 and 19) are left out. On approval these figures go into "Where the numbers come from".

| Figure | Value |
|---|---|
| Sent back by a reviewer at least once | 8 of 12 |
| Failed an automatic check | 0 of 12 |
| Stopped for a person at least once | 8 of 12 |
| … because of a written "Always escalate" rule | 7 of 12 |
| Merged with no person involved | 4 of 12 |
| Cost per change, API-price estimate | $0.28 to $1.05, median $0.57 |
| Average cost by rounds needed (1 / 2 / 3 / 4) | $0.32 / $0.47 / $0.70 / $0.93 (2, 4, 4 and 2 changes) |

Every use says it is 12 changes to one small website. The cost is an estimate at API prices, a different basis from "Under $1 per shipped change" on the home page, which divides the subscription by the changes; the article says so.

## Outside sources

Read at the source on 2026-12-10, fine to cite with a link:

| Source | What it supports | Limits |
|---|---|---|
| [Jellyfish, 15 Apr 2026](https://jellyfish.co/blog/is-tokenmaxxing-cost-effective-new-data-from-jellyfish-explains/) | 12,000 developers at 200 companies, Q1 2026: the top fifth by spend used about $1,822 of tokens and merged about 23 pull requests; the bottom fifth about $3 and 11 | A vendor's own data; shows a link, not a cause. Use these figures, not its "ten times the tokens for twice the output", which mixes two comparisons |
| [IBM, 1 Sep 2026](https://www.ibm.com/think/topics/tokenmaxxing) | The definition; the trend peaked in spring 2026 | |
| [Fortune, 9 Apr 2026](https://fortune.com/2026/04/09/meta-killed-employee-ai-token-dashboard/) | A Meta employee's leaderboard covered more than 85,000 staff and was taken down two days after the news broke | Meta says it didn't ask for that |
| [Zhu, arXiv 2608.08516](https://arxiv.org/abs/2608.08516) | Splits an agent's role into permission (what it can access) and privilege (what it can decide) | One author's preprint, tested only on small samples; doesn't cover reusing existing job descriptions |
| [SWE-CoWork, arXiv 2611.20218](https://arxiv.org/abs/2611.20218) | The two leading models passed about 63% of the target tests but completed fewer than 8% of 101 assignments | Preprint, abstract read only. Responsibilities, bounded knowledge and collaboration behaviour describe the simulated colleagues, not the agent tested |
| [AWS Well-Architected, Agentic AI Lens](https://docs.aws.amazon.com/wellarchitected/latest/agentic-ai-lens/agentops01-bp01.html) | Recommends a written job description per agent, including what is out of scope and when to escalate | Says nothing about reusing existing company rules |

Not to be used until someone reads the original:

- The Nature Machine Intelligence editorial: it exists in search results, but the page asked for a login.
- The New York Times origin story, the 5,000% search rise, the Google Year in Search ranking, and the developer said to have used 210 billion tokens in a week.
- Amazon "shutting down" its leaderboard: reports differ.
- The Faros AI findings, and the t3n, MuleSoft, Zapier, Finout and Future AGI articles.

## How it fits the site

- The three pages sit next to `index.html`. The checks only read pages there and resolve local links from there.
- Each linked home-page section gets one text link to its article. The nav doesn't change: it is already full on a phone.
- "More field notes" lists only articles that exist, because the checks reject links to missing pages. Governance ships without that part; each later article adds the links in both directions.
- The site is well within its 300 KB budget (about 110 KB before the articles). The pages share the existing font files and `styles.css`, so the budget stays as it is.
- Each article gets its own test file, pinning its parts in order, its numbers, a visual in every part, and its links.

## Before the first page is built, by hand

- `factory/project.md`: bring the three articles into scope. It currently rules out a blog and limits the site to one page.
- The 2026-12-09 design doc: point its "Blog" non-goal here, and add any newly approved number to "Where the numbers come from".
- `README.md`: name the new pages.

## Build order

Governance first, since its mock exists; it also adds the shared styles. Then Tokenmaxxing, then Agentic process, one at a time. None of them holds up the site's launch.

## Open, for the owner

1. **Publishing the API-price estimates: decided 2026-12-10, yes.** This replaces the 2026-12-09 design doc's line that API-equivalent cost isn't published.
2. **Three claims already on the home page (settle before Governance goes live).** "About 60% of changes sent back by reviewers" counts jobs that needed two or more rounds. "About 80% merged on the line's own approval, the rest signed off by a person" counts the approver's final verdict. Counted that way, this repo would show 10 of 12 and 9 of 12. The records show 8 of 12 sent back by a reviewer, and only 4 of 12 merged with no person involved. The older figures may be too high in the same way; the private job records would settle it. "The pattern beyond code" also says "Nothing ships without a human decision", which 4 of these 12 changes contradict.
3. **The README says specs and reviews are in this repo (doesn't block the articles).** They are in `factory/jobs/`, which git ignores. Either publish those records or change the sentence. Until then, readers can check the pull requests but not the reviewer counts or costs.

## Left to the builder

Exact spacing, the drawing details of visuals not in the mock, and wording within the messages above.
