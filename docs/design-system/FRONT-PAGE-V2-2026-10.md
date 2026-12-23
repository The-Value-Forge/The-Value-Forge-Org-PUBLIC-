# Front page v2 — the broadsheet and the loom (18 October 2026)

_Brief from the editor, 18 Oct 2026: the front page "looks a bit too AI-like"; lean harder
into a really well designed, high-end landing page, perhaps with animated graphics;
not a start from scratch. Built under the `ui-design` skill and verified by rendering
a local Hugo 0.147.0 build in headless Chromium at 1440px and 390px. Thread T-83._

## Why the old page read as machine-made

Rendered and measured rather than judged from the CSS, the tells were structural:

1. **No lead.** Three columns of near-equal weight, and the largest type on the page
   was a mission tagline. A front page that never says what is new reads as a
   template waiting for content.
2. **A generic network graphic.** Five dots converging on a glowing hub is the stock
   image of "synthesis"; it looked the same whatever the archive held. Its node
   sizes were nominally data-driven but every domain had passed the size cap, so all
   five were identical.
3. **Uniform dressing.** Every block wore a mono eyebrow, a box and an arrow link;
   section numbers 01–05 encoded nothing a reader could use.
4. **Two stacked banners** (the onboarding strip, then the pattern strip) before and
   after the hero.
5. **A skeuomorphic "book cover"** for the Monthly, with a drop shadow — and its
   printed line hardcoded to "Edition One · June 2026" beneath the October edition.

The house rule already said it: *"extra animation and ornament read as AI-generated;
hairlines and precision read as edited."* So the answer to "more designed" was less
furniture and one piece of real work, not more motion.

## What replaced it

| Band | What it does | What it encodes |
|---|---|---|
| Dateline | Date of the newest published artefact, the motto, and "New here?" | Freshness that is true (a build date would not be: the site only rebuilds when content arrives). The onboarding link stays first on the page, as the editor asked on 24 Jul, without a second banner. |
| Lead | The newest Monthly as the headline; this week's synthesis and the four latest signals alongside | The publication's own hierarchy: flagship, week, signal. |
| **The Loom** (ink band) | Every published signal on the lane of each domain it covers, by date; signals spanning domains as vertical seams; the pattern register above, one square per pattern in its first month, filled by status; edition marks on the months they cover | The two axes of synthesis the mission claims — across domains and across time. Nothing illustrative: change the archive and the picture changes. |
| Figures | Signals, weeks running, syntheses, patterns, editions | Counted at build time. |
| Pattern register ledger | The seven most recently revisited patterns: id, title, a five-cell domain span, status, last read | The Gwern principle from the design-principles document — epistemic status as interface. |
| Domains | Five columns: code, name, the existing one-line thesis, signal count | Unchanged copy; counts are real. |
| Subscribe | Unchanged partial | — |
| Colophon | The archive, the method, and the limits | The scope-honesty statement on the front page, from the foundation: closes the epistemic and translation gaps, not incentive or capacity. |

**Gold** appears once: the `VAT` tag on a ledger row whose pattern is designated in
`data/vat_patterns.yaml`. It replaces the pattern strip's `.strip--vat`, with the
same gating; CLAUDE.md's gold rule is updated to name it.

## The motion, and why only this

One animation: when the Loom scrolls into view an ink veil slides off it left to
right over about three seconds, its leading edge a single teal-light hairline — time
passing across the record. It animates `transform` only, runs once, and is armed by
a few lines of inline script **only** when IntersectionObserver exists and the
reader has not asked for reduced motion; without JavaScript, or under reduced
motion, the Loom is simply there. Hovering a mark dims the rest and names it (the
marks are links, kept out of the tab order; the scroll region itself is focusable
and labelled, and the full timeline is one link away).

Everything else is still: a front page that moves everywhere has nowhere to put
emphasis.

## Things found on the way, not fixed here

- **Only 7 of 142 signals carry more than one domain tag.** The mission locates the
  most consequential intelligence at the intersections; the signal layer almost never
  records one. That may be right (signals are single findings, synthesis is where
  domains meet) or it may be a tagging habit. The Loom makes it visible either way.
  An editorial question for the editor, so the figure was deliberately left out of the
  headline numbers rather than published as a statistic about the publication.
- The nav's active "Briefing" ring overlaps its own label at desktop width.
- `onboarding-strip.html` is deleted; its sentence lives at `/method/#reader-key`.

## Removed CSS

The old homepage blocks (hero, pattern strip, signal/pattern cards, syntheses list,
domain list, monthly band, support row and their responsive rules) are deleted.
`.pat-level` and `.domchips` were also used by `/patterns/` and are kept. Verified
by pixel comparison of nine other pages against the previous build: all identical
except `/patterns/timeline/`, which differs between two renders of the *same* build.

## Round two — the pages underneath (18 Oct 2026, after the editor's first look)

the editor: *"on the main page this is really cool but it doesn't quite follow through
underneath now"*, naming the domain pages (no route to anything beyond the newest
five items), the `/domain/` index (still saying content would appear "once the
pipeline is connected") and the pattern register, where how a pattern moves between
states was not clear.

**The lifecycle was being misread, and the page was the cause.** As the translator's
grading discipline defines it, a pattern enters as *provisional* (or *emerging* for a
single tracked occurrence) and climbs to *established* only on three stated tests.
*Qualified*, *contested*, *discarded* and *superseded* are published downgrades, not
steps on the way up. The old register gave "Qualified" a teal pill from the same
family as "Established", and nothing on the page defined either, so it read as a
promotion — to the publication's owner as well as to a stranger.

What changed:

- **`data/pattern_lifecycle.yaml`** — one repo-owned definition of every state,
  restating the translator's grading discipline. The register, every pattern page
  and the front-page ledger read it, so they cannot disagree.
- **One status mark everywhere** (`partials/patterns/status.html`): the glyph's
  shape carries the state (ring, dashed ring, filled teal, half-filled ink, struck
  ring), so colour is never the only signal, and *qualified* is ink, not teal.
- **Trajectories** (`partials/patterns/trajectory.html`): one cell per register
  month — blank before the pattern existed, a status mark in each month it was read,
  a line where it stood unrevisited. VF-P8's provisional → established → qualified
  is now visible at a glance.
- **`/patterns/`** opens with *How a pattern moves*: the climb drawn as a staircase
  with live counts and the promotion tests, then the four downgrades with their
  counts, zeros included. Patterns are grouped by state, strongest standing first,
  each row carrying its basis and trajectory. Per-pattern history moved to the
  pattern's own page.
- **Pattern pages** state *where it stands* (status and its meaning, path through the
  register, which domains it holds across, each linked) and render the record as a
  sequence of named moves: *entered the register*, *reconfirmed*, *promoted to*,
  *downgraded to*.
- **Domain pages** say how much the record holds and link to **the full record in
  the archive** (`/archive/browse/?domain=d01`), and list every pattern the domain
  is part of, with status and trajectory. The archive gained a domain filter that
  the link preselects; Monthly editions, which carry no domain tag because they read
  across all five, count in every domain's record.
- **`/domain/`** is now an index of the five, with what each record holds.
- **Front page:** Loom seams now break where they cross a lane the signal does not
  cover; the nav's active mark is drawn small beneath the label rather than through
  it; numeric pattern order (VF-P2 before VF-P10); and a stray hairline above every
  new section heading, inherited from the global `h2` rule, removed.

Verified as before: local build, 1440px and 390px renders, no horizontal overflow on
any changed page, the archive preselect exercised in Chromium (D02 → 25 signals,
17 syntheses, 4 editions, matching the domain index), and ten untouched pages
pixel-identical below the header (the header differs everywhere by the nav mark,
intended).

Found, not fixed (editorial, not design): all five domain assessments are dated
June 2026 with `next_review: "2026-09"`, so every domain page now publicly promises
a review that is a month overdue. Thread T-84.

## Round three — "some of the links don't appear to be working" (18 Oct 2026)

Every link on the eighteen pattern pages was enumerated rather than sampled:
209 internal links, all resolving, and all 42 PMIDs the register cites,
checked against PubMed, are real papers. What read as broken was **links that
were missing**. VF-P1's founding entry cites eight papers as "PMIDs a, b, …",
and the site's linker only knew the singular "PMID n", so all eight were plain
text. Its other sources (a planning mandate, a parliamentary inquiry, a Board
paper) are named in prose with no link, because the entry predates the
register's structured references. Fixed: the linker handles lists, and the nine
pre-July entries now say why their non-PubMed sources are unlinked.

Reading the citations against their abstracts found the larger point, and the
site now states it: **all seven June patterns entered as established, before
the promotion tests existed**. Every pattern since has entered as provisional.
So the lifecycle explainer added in round two was, for five of the six
established patterns, describing a test they never passed. Those seven carry a
**Founding** tag on the register, the front-page ledger and their own pages,
with a line saying the tests were not applied on entry. The evidence fit of
VF-P1's founding papers, and whether to re-grade, are editorial and
pipeline-owned: thread T-85.

## Round four: the timeline, the grades and the rules page (18 Oct 2026)

- **`/patterns/timeline/` rebuilt as the full Loom.** The old page drew its
  chart in the browser from a JSON blob. It rendered differently on each load,
  which was the one page that failed the pixel comparison in round one. Its
  legend also promised "dot size = evidence weight", which nothing defined. The
  Loom is now a partial (`partials/loom.html`) shared with the front page and
  drawn at build time. At full width it adds filter chips (cross-domain,
  signals only, patterns only; hidden without JavaScript) and **the record,
  month by month** in text: editions, syntheses, cross-domain signals, and
  every register move, including the October re-grade. The picture is never
  the only way in. `assets/js/timeline.js` and its CSS are deleted. The Loom
  now scrolls to the present even under reduced motion; before, only the
  animated path did.
- **Grade cards and graded statuses**: see `docs/audits/pattern-regrade-2026-10.md`.
  Every reader of the register goes through `partials/patterns/graded.html`, so
  the register, the front-page ledger, the Loom marks, domain pages and the
  timeline cannot disagree.
- **`/patterns/grading/`**: the rules in prose, under the Patterns menu.
