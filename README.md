# The Value Forge

**An independent clinical intelligence publication.** The Value Forge synthesises evidence from NHS practice, policy, and international health systems to define what good looks like — and to make the gap visible.

The editorial filter is **value-added time (VAT)**: of all the time a patient spends in contact with NHS services, how much of it genuinely adds value to their health, function, or experience? Evidence that narrows this gap is the signal. Everything else is noise.

## Three domains, one question

The publication covers three clinical domains — not as separate bulletins, but as three lenses on the same question: where does NHS practice stand against world best practice?

| | |
|---|---|
| D01 | Acute Frailty |
| D03 | Palliative Care |
| D04 | Therapies & AHPs |

Clinical psychology (D02) and OPAT (D05) were covered until November 2026. Their pages are kept, and labelled as archived.

The most consequential intelligence emerges at the intersections between domains, not within any single one. A weekly synthesis draws these threads together. Findings that recur are registered as VF-Patterns, each with a status and a dated history.

## What the site publishes

- **Signals** — individual evidence items with national significance, labelled by evidence type and finding status; most studies also carry [two scores out of ten](https://thevalueforge.org/method/scoring/): can you trust it, and does it matter to the person
- **Syntheses** — weekly cross-domain synthesis: where the evidence lines up and where it diverges
- **Pattern register** — cross-domain patterns, their status and their evidence trail
- **Evidence timeline** — how the evidence base has developed across the domains
- **Monthly review** — the flagship deep cross-domain analysis, published each month and substantially fuller than the weekly synthesis
- **Corrections** — errors put right after publication, and what was changed

## How content arrives

Content is produced by scheduled AI routines. One of them, the translator, writes each week's articles to a private Drive folder. Every day a GitHub Action in the private working repository runs `scripts/drive_sync.py`, which checks the new files and adds them to `content/` and `data/`. Netlify rebuilds the site from there.

The articles are written by AI, and no person reads one before or after it is published. [How this publication is produced](https://thevalueforge.org/method/production/) sets out each step.

The rule is that no clinical or factual claim is published without a verified source, and that its wording matches the source's design, population, and effect exactly. It has been broken, and the cases put right are listed on the [corrections page](https://thevalueforge.org/corrections/).

## Build

```
npm install
hugo --minify
npx pagefind --site public
```

Hugo v0.147.0. Search is [Pagefind](https://pagefind.app/), indexing the built `public/` directory.

## Repository layout

```
content/          signal, synthesis, monthly, domain pages, patterns, method, corrections, archive
layouts/          Hugo templates and partials
assets/css/       tvf-tokens.css (design tokens) + main.css
data/             patterns.json (the pattern register), evidence_scores.json (the paper scores),
                  known_errors.json (faults found and not yet put right), corrections/ (one note
                  for each correction)
scripts/          drive_sync.py, which publishes each cycle; rubric_score.py, which turns what was
                  recorded about a paper into its two scores; and four smaller scripts
docs/             the foundation documents and the design reference
docs/method/      the written rules for scoring a paper, and what each reader is asked to record
docs/translation/ the instructions two routines run on today: the translator, which writes every
                  article and opens with the style charter, and the monthly review
.claude/skills/   the craft notes AI sessions work from when they change the site
```

Folder ids, channel addresses and the names of local places are taken out of the instructions. The scoring rules name records of their own tests (under `store/` and `docs/audits/`) that stay in the private repository.

The Action itself is not here, because a copy of it would run in this repository without its keys and fail. To publish from a repository of your own, run `scripts/drive_sync.py` and then `scripts/art_sync.py` on a schedule, with `GDRIVE_SERVICE_ACCOUNT_KEY`, `GDRIVE_FOLDER_ID` and `ART_POOL_FOLDER_ID` set, and commit what they change.

## What this repository is

A copy of the working repository, made again by a program when the site's source changes, and last refreshed on 31 December 2026. The working repository is private, so its day-to-day history is not here, and neither are the routines that gather, score and check the evidence. The site can be a few days behind this copy.

## Licence

Content published under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). No NHS branding. No local organisation branding.
