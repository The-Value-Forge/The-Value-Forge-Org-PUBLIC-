---
name: design-review
description: >-
  Review The Value Forge's live or built pages for visual quality and drift —
  spacing, alignment, hierarchy, measure, register discipline and consistency
  ACROSS pages — and write a findings report. Use when asked "does this look
  right", "it looks off", "review the design", after a run of UI changes, or as a
  periodic check on the shipped site. It judges what exists; it does not make or
  change anything.
---

# Design review — judging the shipped pages

Adapted from `jezweb/claude-skills` → `plugins/frontend/skills/design-review`
(MIT, © 2025 Jeremy Dawes), read in full on 31 Oct 2026 before adoption under the
skills board's standing security rule. Its seven-area checklist and severity
scale are kept; everything that assumes a product app (Tailwind classes, dark
mode, one call-to-action per page, shadow levels, loading and disabled states) is
removed, because this is a static editorial site with a locked design system and
none of those apply or all of them conflict.

## Lane — what this owns and what it defers

- **Owns:** the judgement pass on pages that already exist, and the report.
- **Defers to `ui-design`** for every rule (tokens, registers, gold-as-VAT-only,
  hairlines, radius). This skill checks the rendered page AGAINST those rules; it
  never restates or extends them. If a finding needs a new rule, it says so and
  stops.
- **Defers to `site-verify`** for how to render and screenshot (mirror loop,
  breakpoints 375/768/1120, page sweep set). Use its loop; do not invent another.
- **Defers to `web-quality`** for accessibility conformance (WCAG 2.2) and
  performance. Do NOT use the generic `design:accessibility-review` skill here:
  it audits against WCAG 2.1 and lists 2.5.5 (44px targets) as AA, which it is
  not — 2.5.5 is AAA, and the 2.2 AA criterion is 2.5.8 at 24×24.
- **Never edits.** A review that starts fixing stops reviewing. Fixes go through
  `ui-design` as a separate change, after the report.

## Measure first, then look

Three bugs in July were invisible in the CSS and only appeared under
measurement, and one "outage" existed only in a bad measurement (CLAUDE.md). So
every finding below that CAN be a number IS a number, taken from the rendered
page with Playwright (`getComputedStyle`, `getBoundingClientRect`), and every
number is checked against the page before it is reported. Screenshots are for the
findings that are genuinely visual; they are not the measurement.

## What to check

**1. Spacing and alignment.** Left edges of headings, body and cards share one
x-coordinate per column at each breakpoint (measure, ±1px). Gaps between repeated
items (cards, archive rows, ledger rows) are identical within a list. Vertical
spacing values come from a small repeated set; list any value that occurs once.

**2. Measure and type.** Body prose width in characters, COUNTED on the rendered
lines (`probe.cjs` does this) — report it per template. Never compute it as
container width ÷ `ch`: a `ch` is the width of a zero, and running text in the
body face is narrower, so `80ch` held about 105 characters a line and passed this
check for months (found 21 Nov 2026). The house measure is `--measure: 68ch`,
86 to 93 characters, the editor's choice that day. Line-height per register.
Heading sizes resolve onto the `--vf-text-*` ramp at desktop; any computed size
off the ramp is a finding. Heading hierarchy is visible: each level smaller or
lighter than the one above.

**3. Register discipline (measured, not read).** For every text element, the
computed `font-family` matches its register: prose → body sans, headlines →
Georgia, labels/dates/nav/tags/data → IBM Plex Mono. Report each element whose
family is wrong, with its selector.

**4. Colour on the page.** Collect every computed `color`, `background-color`
and `border-color` in use and map each to a `--vf-*` token value. An unmapped
colour is a finding. Gold appearing anywhere outside the `ui-design` gold list is
a High finding.

**5. Component consistency across pages.** The same component (pill, card,
domain mark, source list, pattern link) has the same padding, radius, border and
type on every page it appears on. Radius values in use are only those
`ui-design` allows. This cross-page check is the one nothing else here makes —
`site-verify` compares a page with itself before and after, not with its
siblings.

**6. Hierarchy.** Squint test on the screenshot (blur it): does the one element
the page exists for still lead? Per `ui-design`, boldness is spent in one place
per view — two competing accents is a finding.

**7. Responsive.** At 375px: no horizontal scroll (`scrollWidth` vs
`clientWidth`), tables scroll or stack, nav usable, targets meet the
`web-quality` standard. At 768px: no awkward gaps or orphaned columns.

**8. Readability floor (distilled 21 Nov 2026 from Impeccable, Apache-2.0, and
Hallmark, MIT; ideas only, no text or code copied).** Run
`node .claude/skills/design-review/probe.cjs <base-url> <path> ...` against a
build served on localhost, then re-measure each finding before reporting it:

- **Contrast.** Text at 4.5:1 against what it is actually drawn on, 3:1 at 24px
  or larger. Light text on the dark header and footer counts too.
- **Size follows the job.** A full sentence is never below `--vf-text-sm`; a label
  may sit at `--vf-text-xs`, never smaller.
- **Measure.** Characters per line, counted, about 86 to 93 on prose.
- **A heading belongs to what follows it.** The space above a heading is larger
  than the space below it.
- **Headings in order.** No level skipped going down (a `<summary>` that wraps
  page content is not a heading).
- **No lone last word** on a paragraph; `text-wrap: pretty` is on prose.
- **Nothing hidden until a script runs**, and no sideways scroll at 320 to 1920.

Three judgements the probe cannot make, all from the same two sources:

- **Say what the page is for before judging it.** Read (understand something),
  Operate (do something), Persuade (decide), Experience (explore). A page that is
  two of these without saying so reads as muddled; the domain page was.
- **The echo.** A fact (a count, a date, a total) printed in four or more places
  on one page is filler. Say it once, where it does work.
- **The eyebrow test.** Small text above a heading stays only if it carries a fact
  the reader would otherwise lack. Delete it and reread; if nothing was lost but
  a name for what follows, it was decoration.

Where the house style differs on purpose: both sources count spaced capitals on
labels, mono labels, "A · B · C" strings and cream paper with serif headlines as
signs of machine-made pages. They are this site's editorial system, set by the
editor; report them only if a cold reader trips on them, never as defects.

**9. Read it cold.** Before a redesign is called done, have it read by readers
who have never seen it, each with one persona and only the URL, none seeing the
others' notes or our reasoning: a designer, a historian (does the order of events
hold), a clinician, a service manager, a patient or carer. Each says what the page
is for, where they got lost, what they misread, and the three changes that would
help most. Rank what they find:

## Severity

- **High** — breaks a `ui-design` hard rule, or looks broken (overflow at 375px,
  invisible text, decorative gold, wrong register on a headline).
- **Medium** — drift: off-ramp sizes, one-off spacing, the same component styled
  two ways on two pages, measure outside the house range.
- **Low** — 1–2px misalignment, a single inconsistent gap.

For cold readers, rank by effect on the reader rather than by rule: **blocking**
(a reader cannot find or understand what the page is for), **major** (a reader
misreads something), **minor** (a reader slows down), **polish**. Separate what
several readers found from what one did.

The 21 Nov backlog of sentences at 11px was cleared the same day (the confidence-map note, the standards meta line, the blocks legend line, the timeline's "Reconfirmed, unchanged" line). Labels that read as sentences, such as the graded-entry counts and "0 on …" on a card, stay at the label size by design.

## Report

Write to `docs/audits/design-review-YYYY-MM-DD.md` (docs-only, so no Netlify
build):

```markdown
# Design review — YYYY-MM-DD
Pages: [the site-verify sweep set, plus anything named] · Source: [live | preview | local build]

## Overall
[Two sentences, plain.]

## Findings
### High
- **[what]** at [page · selector · breakpoint] — measured [value] against [rule in ui-design] → fix belongs to [ui-design change]
### Medium
### Low

## Holding up
[What is consistent and should not be touched.]

## Not checked
[Pages, breakpoints or classes this pass did not reach — stated, never implied.]
```

The "Not checked" section is mandatory, for the reason `preflight.py` gives: a
review that lists only what it found reads as a clean bill of health for what it
never looked at.

## Validation checklist

- [ ] Every numeric finding was re-measured on the page before it was written
- [ ] Every finding cites the `ui-design` rule it breaks, or is labelled as a
      proposed new rule
- [ ] Cross-page consistency (section 5) was checked, not only single pages
- [ ] "Not checked" is filled in
- [ ] Nothing was edited
