---
eyebrow: "Reference"
title: "The workings"
description: "Every grade on this site written out as a chain of steps: what each step takes in, what it gives out, which steps are rules and which are judgements, and the question each thinker asks along the way."
date: 2026-10-29
lastmod: 2026-12-31
sources:
  - authors: "Guyatt GH, Oxman AD, Vist GE, et al."
    title: "GRADE: an emerging consensus on rating quality of evidence and strength of recommendations"
    container: "BMJ"
    year: 2008
    detail: "336(7650):924-926"
    doi: "10.1136/bmj.39489.470347.AD"
    pmid: "18436948"
  - authors: "Iorio A, Spencer FA, Falavigna M, et al."
    title: "Use of GRADE for assessment of evidence about prognosis: rating confidence in estimates of event rates in broad categories of patients"
    container: "BMJ"
    year: 2015
    detail: "350:h870"
    doi: "10.1136/bmj.h870"
    pmid: "25775931"
  - authors: "Schünemann HJ, Cuello C, Akl EA, et al."
    title: "GRADE guidelines: 18. How ROBINS-I and other tools to assess risk of bias in nonrandomized studies should be used to rate the certainty of a body of evidence"
    container: "Journal of Clinical Epidemiology"
    year: 2019
    detail: "111:105-114"
    doi: "10.1016/j.jclinepi.2018.01.012"
    pmid: "29432858"
  - authors: "Lewin S, Booth A, Glenton C, et al."
    title: "Applying GRADE-CERQual to qualitative evidence synthesis findings: introduction to the series"
    container: "Implementation Science"
    year: 2018
    detail: "13(Suppl 1):2"
    doi: "10.1186/s13012-017-0688-3"
    pmid: "29384079"
  - authors: "Wong G, Greenhalgh T, Westhorp G, Buckingham J, Pawson R"
    title: "RAMESES publication standards: realist syntheses"
    container: "BMC Medicine"
    year: 2013
    detail: "11:21"
    doi: "10.1186/1741-7015-11-21"
    pmid: "23360677"
---

Three judgements on this site are easy to confuse. A **score** describes one paper: how far it can be trusted, and how much it says about the person. A **confidence grade** says how sure all the evidence behind a claim makes us. A **pattern's status** says where a pattern stands in its life on the register. A high score does not raise a grade, and a high grade does not settle a status.

This page is about the grade and the status. [How papers are scored](/method/scoring/) covers the scores. Every grade comes out of the same chain of steps, written out here one at a time, so that anyone can follow a grade back to where it came from and check it.

Each step is marked as one of three kinds:
- **Rule.** Given the same inputs, anyone applying it gets the same answer. Most rules are applied by code, so they cannot drift.
- **Judgement.** A trained reader could reasonably disagree. Each one says how the disagreement is contained.
- **Judgement, then rule.** A judgement feeds a rule. The judgement is where to look if you disagree with the result.

Each step also names the question the publication's [reasoning framework](/method/foundations/) puts to it. The six thinkers are not a separate stage. Their questions are asked at the point where the failure each one guards against would get in.

A few symbols keep the steps short. **c** is one claim. **s** is one source. **P** is a pattern, and **D** a domain.

## 1. What kind of claim is it?

{{< rule kind="judgement" >}}type(c) ∈ { effect, mechanism, experience, state of the system, natural history, harm from exposure }{{< /rule >}}

A claim is typed by the question it answers, never by how strong its evidence looks. "Thirty per cent lose function in hospital" is natural history. "Lying in bed causes it" is harm from exposure. One sentence can make both, and then each is graded separately. The type decides which method grades the claim in step 4. This step stops a claim being graded by whichever method flatters it.

*The question (Lennox):* what is actually being claimed, and what is only being inferred from it?

## 2. Which sources count?

{{< rule kind="mixed" >}}counts(s, c) = fit(s, c) ∈ { tests, bears on }  AND  s is not already counted  AND  s is not recognition{{< /rule >}}

Each source is marked as testing the claim, bearing on it, or not testing it. That mark is a judgement, written down with one line saying why. Then two rules apply:
- **A study counts once**, however many times it is cited.
- **Recognition never counts.** Mandates, inquiries, guidance, board papers, endorsements and this publication's own articles are all recognition. They are listed, so you can see what was set aside, and never counted as evidence that the claim is true.

*The question (Weinstein):* has this consensus been earned by evidence, or is it held in place by who said it?

## 3. Where does the grade start?

{{< rule kind="rule" >}}start(c) = the starting level for type(c) and the design of its evidence{{< /rule >}}

| Type of claim | Evidence | Starts at |
|---|---|---|
| Effect | Randomised trials | High |
| Effect | Observational studies | Low |
| Natural history | Cohorts that follow people over time | High (Iorio et al., 2015) |
| Harm from exposure | Observational studies | Low, and moves up only as in step 4 |
| Harm from exposure | Experiments, such as bed rest in healthy volunteers | High, and moves down for indirectness |
| Experience | Qualitative studies | High, and moves down on its four questions |
| Mechanism, and state of the system | Any | No fixed start: judged directly against its own questions |

The effect and natural history rows follow GRADE (Guyatt et al., 2008; Iorio et al., 2015), and the experience row follows GRADE-CERQual (Lewin et al., 2018). Mechanism is judged by realist questions (Wong et al., 2013). The test for a state of the system is this publication's own, and it says so: who collected the figure, how and when; whether the source is independent of the body whose interests it touches; and whether the figure can be traced to a primary dataset.

## 4. How sure are we?

{{< rule kind="mixed" >}}conf(c) = start(c) − (each downgrade, 0, 1 or 2 levels) + (each upgrade, 0, 1 or 2 levels), kept within { very low, low, moderate, high }{{< /rule >}}

The downgrades are the five GRADE domains: risk of bias, inconsistency, indirectness, imprecision and missing studies. For experience they are CERQual's four questions instead: how well the studies were done, coherence, adequacy of data, and relevance. Upgrades are allowed only for observational evidence. They apply to a large effect, to a dose-response, or where confounding would have shrunk the effect seen. Each move is a judgement, and each is named. The arithmetic is a rule.

Indirectness carries the publication's population lens. Evidence from another health system, or from people unlike those in areas of high deprivation or dispersed rural areas, is marked down for it where the difference matters.

Two caps are rules:

{{< rule kind="rule" >}}if no source behind c is published or official, then conf(c) ≤ low{{< /rule >}}

{{< rule kind="rule" >}}sources that share one blind spot count as one line of evidence, however many there are{{< /rule >}}

*The questions:* what is known, what is reasonable inference, and what is speculation presented as settled (Lennox)? Is this guidance being read against the people it lands on (Baxandall, the period eye)? Base rates before vivid cases (Data, anchored in Kahneman).

## 5. How far does the evidence reach towards the person?

This is the [value-added time reading](/method/value-added-time/). It is made for every claim about the effect of care, and it is a separate question from step 4.

{{< rule kind="mixed" >}}reach(c) = the rung nearest the person on which an outcome was measured and moved<br>person ▸ harm ▸ place ▸ function ▸ process ▸ none{{< /rule >}}

Whether an outcome "moved" is read from the source. That is the judgement. Taking the highest rung reached is the rule. The rungs, nearest the person first:
- **person:** what the person would judge. That means goals, quality of life, capability or self-rated health. Satisfaction alone does not count, and nor does a difference in quality-adjusted life years alone.
- **harm:** harms the person experiences, such as delirium, falls, drug reactions or pain.
- **place:** being alive and where the person chooses. Place of death counts only where the person's preference was recorded.
- **function:** function in daily life.
- **process:** measures that serve the system, such as length of stay or readmission.

Five more fields sit beside it:
- **person:** shown, not shown, or never measured. Where it was measured, its own confidence is graded as in step 4.
- **cost:** the time the care takes from the person. It is reduced, unchanged, increased or never measured, and savings to the service do not count.
- **accompanied** and **carers:** each either measured or not.
- **equity:** results reported separately for frail or deprived people, or not.

The rung is recorded and is no longer shown. Since November 2026 the site shows whether the person was asked, and what they said. Each reading names the result that would show it wrong. Hard cases follow written rules. Symptom scales sit on harm. Physiological markers sit on process. An adverse effect is a harm, not a cost. A carer's gain is recorded for the carer, not the person. Mixed evidence is read at its weakest consistent point.

*The question (McGilchrist):* does this see the whole person, or only the part that was measured?

## 6. A pattern starts from what we already said

{{< rule kind="judgement" >}}for each D in span(P):  P confirms, qualifies or contradicts assessment(D){{< /rule >}}

{{< rule kind="rule" >}}assessment(D) is revised only from outside evidence, never from P{{< /rule >}}

The domain assessment is the starting point. In the terms of probability it is the prior, and the pattern's evidence is what moves it. It is never evidence for the pattern, because a record that counts its own earlier view as support is only agreeing with itself.

*The question (Schmachtenberger):* what is structurally producing what we see, and does it show up where the domains meet, not only inside one?

## 7. The checks every pattern faces

{{< rule kind="mixed" >}}for P: fit · independence · applies here · reach · domains earned · rival explanation · what would prove it wrong{{< /rule >}}

These are the seven checks on [how we grade](/patterns/grading/). Steps 2, 4 and 5 above carry the first four. The other three:

{{< rule kind="rule" >}}domain D counts for P only if some source s with counts(s, P) sits in D{{< /rule >}}

{{< rule kind="judgement" >}}rival(P) = the most plausible other explanation, and whether it is ruled out{{< /rule >}}

{{< rule kind="rule" >}}falsifier(P) must exist, as an observable result, and is tested each month{{< /rule >}}

*The question (Holmes):* working from the evidence alone, what else would produce this, what has been ruled out, and what would change the conclusion?

## 8. The pattern's standing and status

{{< rule kind="rule" >}}standing(P) = the lowest conf(c) among P's claims{{< /rule >}}

A pattern is never stronger than its weakest claim. Its page shows every claim with its own grade, so a strong claim is not hidden behind a weak one.

{{< rule kind="rule" >}}established(P) = every conf(c) ≥ moderate  AND  read in ≥ 2 monthly reviews  AND  every domain earned  AND  rival addressed{{< /rule >}}

{{< rule kind="rule" >}}provisional(P) = on the register  AND  falsifier stated  AND  NOT established(P){{< /rule >}}

{{< rule kind="mixed" >}}narrowed(P): the confidence holds only for a narrower claim, which replaces the wording<br>contested(P): a source at least as strong points the other way, unanswered within a month<br>discarded(P): the evidence favours the opposite, or every outside source it cites has been read and none fits{{< /rule >}}

A pattern moves one status at a time, and every downgrade is published with its reason.

*The question (Data):* is the result honest about what is not known, whether or not that is welcome?

## 9. Adding it up: the profile

{{< rule kind="rule" >}}strong = { c : conf(c) ∈ { moderate, high } }<br>shown = count of c in strong where person = shown<br>firmly shown = count of those whose person-judged outcome is itself graded moderate or high<br>never measured = count of c in strong where person = never measured{{< /rule >}}

The profile is these counts, for each domain and for the register, alongside how far each claim's evidence reached. It is computed by code from the readings stored with each claim. Nobody types the figures, and the site's checks fail if they drift. It is never combined into a score, because a score invites being read as a verdict on a service. It has not been shown since November 2026, because side by side the counts read as a ranking of domains ([value-added time](/method/value-added-time/#what-was-withdrawn-in-november-2026)). It is still kept, in the site's [public copy](/method/open-source/). A rising count would mean that the evidence asks people more often. It would say nothing about whether anyone's care improved.

## 10. Over time

{{< rule kind="rule" >}}snapshot(month) is written while the month is open and never rewritten after it closes{{< /rule >}}

{{< rule kind="rule" >}}history(P) only grows: each month that reads P adds a dated entry with its evidence, its status and its reading{{< /rule >}}

A correction is made at source and appears in the next month, with a note of what changed. Nothing is quietly rewritten.

## Who checks the judgements

Every step marked as a judgement can be wrong. Three things contain that, and **all three are done by AI**: no person checks the judgements, which is stated plainly on [how this publication is produced](/method/production/).
- **Two independent passes.** The October 2026 re-grade of the register was done twice, by passes that could not see each other, and they agreed on 15 of the 18 pattern statuses. Eight patterns graded again in December 2026 had one reader and then the review panel, which saw that reader's draft. In a domain's evidence, anything that moves a grade is checked by a second pass that cannot see the first. Where they disagreed, the disagreement is shown on the pattern's page. For a value-added time reading, the more cautious reading stands.
- **A second reading each month.** The monthly review grades in one pass. Its rules require it, before proposing a change of status, to argue the opposite case from the same evidence and keep the change only if it survives. That reading is not blind, and it is not described as one.
- **A read before publication, and one after.** From 9 January 2027 each cycle is read against its sources on Saturday, before it is published, unless that reading has not finished by six in the evening. It is read afresh on Monday, by a reader who is not told what the first one found. A fault found on Saturday is put right before anyone reads it, so it is not on the [corrections page](/corrections/), which lists only what readers could have seen. Both readers are the same kind of AI, so a fault that both miss is in neither count.

## What is running, counted from the site

{{< workings-status >}}

## What no formula can do

The chain shows where every grade comes from. It does not make the judgements right. Whether a source really tests a claim, whether a rival explanation has really been ruled out, and whether an outcome really moved are all judgements. They are written down so they can be argued with. The six thinkers are there to make those judgements harder to get wrong, not to replace them.
