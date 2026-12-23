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

- **Signals** — individual evidence items with national significance, labelled by evidence type and finding status; most papers are also [scored against ten written questions](https://thevalueforge.org/method/scoring/)
- **Syntheses** — weekly cross-domain synthesis: where the evidence lines up and where it diverges
- **Pattern register** — cross-domain patterns, their status and their evidence trail
- **Evidence timeline** — how the evidence base has developed across the domains
- **Monthly review** — the flagship deep cross-domain analysis, published each month and substantially fuller than the weekly synthesis
- **Corrections** — errors put right after publication, and what was changed

## How content arrives

Content is produced by an automated weekly pipeline. A translator routine synthesises internal evidence outputs and writes public-register markdown to a dedicated Drive folder. A GitHub Action (`drive-sync.yml`) syncs new files into the Hugo content tree each day; Netlify rebuilds on commit. That happens in the private working repository. The copy of the Action here has its schedule removed and does not run. The translation rules — style charter, schema, and citation requirements — are in `docs/translation/`, where the highest version number is the newest and may not be in use yet.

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
content/         signal, synthesis, patterns, monthly, domain pages, method, corrections, archive
layouts/         Hugo templates and partials
assets/css/      tvf-tokens.css (design tokens) + main.css
data/            patterns.json (the pattern register), evidence_scores.json (the paper scores),
                 corrections/ (one note for each correction)
scripts/         drive_sync.py — Drive → repo sync used by the Action, and four smaller scripts
docs/            foundation documents, design system reference, translation charter, and the
                 translator and monthly routines with folder and channel ids removed
.claude/skills/  the craft notes AI sessions work from when they change the site
```

To run the Action in a repository of your own it needs three secrets: `GDRIVE_SERVICE_ACCOUNT_KEY`, `GDRIVE_FOLDER_ID` and `ART_POOL_FOLDER_ID`.

## What this repository is

A snapshot of the working repository, refreshed every quarter and last refreshed on 23 December 2026. The working repository is private, so its day-to-day history is not here, and neither are the routines that gather the evidence.

## Licence

Content published under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). No NHS branding. No local organisation branding.
