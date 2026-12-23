# Page anatomy: one layout for every page

Written 7 November 2026, Phase 2 of `docs/TURNAROUND-PLAN-2026-11.md`. Measured from a local build of the site at 1120px and 375px, the same instrument as `docs/audits/design-review-2026-10-31.md`. The standard here is not new design. Its values were already decided and already live as tokens in `assets/css/main.css`; most templates simply do not use them.

## 1. What is decided already

- **Page width:** `--max-width: 72rem` (1152px), with a 24px gutter (`--sp-6`) inside `.container`. Every template already sits in this container. Unchanged.
- **Prose:** `--measure: 80ch` at `--prose-size` (`--vf-text-xl`, 20px). The editor's decision of 9 August 2026, recorded in `main.css` with its reasoning; 80ch is outside the generic 45-75ch rule on purpose, made comfortable by the 20px size. Do not reopen it.
- **Spacing scale:** `--sp-1` to `--sp-16` (4px to 64px) in `main.css`.
- **Type scale:** `--vf-text-xs` to `--vf-text-4xl` (11 to 44px) in `tvf-tokens.css`.
- **Radius:** 4px default, 999px for pills (`ui-design`, CLAUDE.md design rule 5).

## 2. What the pages actually do (measured 7 November 2026, 1120px)

**A correction to the first draft of this section.** It reported prose from 51 to 106 characters across templates. That measurement took the first long paragraph on each page, which on articles and the front page is the standfirst, capped separately at 58ch. Measured again on body paragraphs only:

| Template | Body text |
|---|---|
| Signal, synthesis, monthly singles; grading | 80ch at 20px, centred: the standard, already met |
| Method: production, value-added time, workings | 106ch at 16px: the standard not applied (`.single--method` was never added to the article column) |
| Method index | 80ch at 17px: 17px is off the type scale |
| Domain page | assessment 80ch at 18px; evidence entries 72ch and lists 106ch at 16px: mixed |
| Pattern singles | 66 to 72ch at 13 to 16px: interleaved history and tables, deliberately outside the article column |

**Two left edges are deliberate, not drift.** After the editor raised the width on 9 August, the rule written into `main.css` is that a reading page centres its column and an index page left-aligns its intro with its cards and title. The first draft of this file proposed one left edge; that would have reversed his decision without saying so, and is withdrawn.

**The space above the title differs because the rows differ.** Article pages carry a back link, a breadcrumb, a date or domain row and an eyebrow; index pages carry fewer. With the rows of section 3C, that is consistent, not drift.

Also measured: `--radius: 2px` against the 4px rule, and 26 font sizes between 8.5 and 10.5px, below the type scale's 11px floor, across the masthead, front page and register.

## 3. The standard

**A. Two modes, as decided on 9 August.** A reading page (article, method page, simple page) centres its column on `--measure`. An index page (lists, the front page, the archive, the domain page's grids) left-aligns its intro and cards to the container's inner edge. No third mode, and no per-page width.

**B. One prose column.** Running text on every template uses `max-width: var(--measure)`, `font-size: var(--prose-size)` and one line-height, `1.6`, held as `--prose-leading` beside `--measure`. A standfirst or lead is set at the same size in `--vf-ink-mid`, on the same measure. Smaller text is for labels, captions, data and cards, never for reading.

**C. One page header.** Every page except the front page opens with the same block, in this order, each row optional:

1. breadcrumb (mono, `--vf-text-xs`)
2. eyebrow (mono, `--vf-text-xs`, uppercase, tracked)
3. title (serif, `--vf-text-4xl`, 44px)
4. standfirst (B above)
5. meta row (mono, `--vf-text-xs`: date, domain, evidence label)

Spacing is fixed, so what changes between templates is only which rows appear:
- masthead to the first row of the block: `--sp-12` (48px), from `main`'s top padding, and nothing else adds to it;
- between rows 1, 2 and 3: `--sp-3` (12px);
- title to standfirst: `--sp-4` (16px);
- standfirst to meta row: `--sp-4`;
- block to first content section: `--sp-12`.

The front page keeps its own opening, the one signature moment: the larger title (61px at desktop) and its lead. Its distance from the masthead is set to the same `--sp-12`, so the signature is the title, not the spacing. The monthly single's 49.6px title goes back to 44px, because the edition is already marked as the flagship by its masthead and art.

**D. One section rhythm.** Between major sections of a page: `--sp-16` (64px). Between blocks within a section: `--sp-8` (32px). Taken from the front page, which uses 64px section padding.

**E. Radius 4px**, by changing the one token `--radius`.

**F. Nothing below 11px.** Masthead and footer labels move onto `--vf-text-xs`.

## 4. Done on 7 November 2026 (first layout pull request)

- `.content-body.single--method` joins the article column: the three method pages now read at 80ch and 20px, centred, like every other reading page. Their one wide table scrolls inside its own frame.
- 17px (`1.0625rem`) moved onto the scale at `--vf-text-lg`.
- `--radius` is 4px.
- All 26 sizes below 11px moved to `--vf-text-xs`. The masthead strap's tracking went from .34em to .2em so it still fits a 375px screen at 11px.
- Found on the way and fixed: on phones the newsletter Subscribe button ran past its card and was clipped, because the email field would not shrink (`min-width: 0`).
- The wordmark's coloured full stop is removed. It had been there since 11 June 2026, encoded nothing, and is the device the editor named as generic on 7 November. The seam mark beside the name carries the identity.
- Masthead, found by looking rather than measuring tokens: `.mast { padding: 20px 0 }` zeroed the container's side gutter, so on phones the logo touched the screen edge and on desktop it sat 24px left of the page content. Now `padding-block`. The strap ("Clinical Intelligence Synthesis") only fitted under the wordmark at an illegible 8.5px; at 11px it ran under the first nav item, so it is kept for screen readers and hidden visually.
- The navigation's infinity mark wraps the current item again, as it did before 18 October 2026 (thin 1.5 stroke, scaled to the label), at the editor's request on 7 November.
- Front page lead: the week and the month at equal billing (editor, 7 November). Two equal panes, the same title size (24px to 44px on the scale), standfirst and call to action, each kicker naming the axis it reads: the week across the domains, the month across the weeks. The latest signals sit in a row beneath. The page h1 is the publication's name, hidden visually, since neither piece outranks the other. The unused rules of the old lead are removed.
- **The rule for which mode a page takes, settled 7 November after the editor saw dead space at 1910px on several pages:** a page that is only prose is a reading page, one centred column sized to its own text; a page with cards or grids takes the full width, left-aligned. Applied: `/method/` (was a left-aligned index, now centred at 18px), the default list template (`/synthesis/`, taxonomy terms: a text list, now centred at 18px), and the simple pages (about, corrections, legal, terms), whose text sat in an 18px index-intro block inside a 20px column and stopped about 100px short of the right edge; their text now takes the 20px reading size. Measured at 1910, 1120 and 390px: every prose page has equal space either side.
- **Applied to every page, not a sample (7 November, after the editor: "you haven't done it on all pages and sub pages").** All 247 pages in the build were crawled at 1910, 1120 and 390px and scored by where their paragraphs sit. Further reading pages centred: the domains index and all five domain pages, the monthly editions list, feedback, and all 20 pattern pages (whole page in one column, so their tables never step against the prose; none overflows the column). Left full width by design: the front page, the signal list, the archive, the pattern register, the timeline and perspectives, which are grids, galleries and charts. Result: no page has a one-sided gap, none scrolls sideways at 390px.
- Known and left for the product brief: on phones the twelve-item menu wraps to four rows (about 220px). The brief's shorter menu fixes it at the cause.
- Not changed: the domain page's evidence entries, which the catalogue-entry design (`design studies`, 7 November) replaces, and the pattern singles, which are interleaved by design.

## 5. How it is applied, and checked

- One change to `assets/css/main.css`, not per-template rewrites: the three page-level rules (left edge, prose column, page header) are written once and the per-template overrides they replace are deleted. No new class names unless an override cannot be removed without one.
- Before and after, the measurement in section 2 is re-run on every template at 1120px and 375px. Done means: every page header starts 48px under the masthead; reading pages centred and index pages left-aligned, nothing else; every reading column 80ch at 20px; no horizontal scroll at 375px; no font size below 11px.
- Reviewed with the `design-review` skill against this file, on a deploy preview at desktop and phone width, before it goes to the editor for his word.
- Then `audit_css.py` learns the rule that stops it drifting back: no `max-width` on reading text other than `var(--measure)`, and no literal font size. That is a check repairing something broken, which the plan allows.
