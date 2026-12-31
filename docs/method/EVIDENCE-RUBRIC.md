# The evidence rubric

Version 0.6, 30 December 2026. Versions 0.1 to 0.3 each passed a blind two-pass test (`store/eval/`); 0.4 settled two anchors, the scope of criterion 8 and the grain of criterion 9. Version 0.5 makes two scores out of ten from the marks, stops a strength from hiding a flaw, and asks about bias in the way each kind of study can go wrong. Its one new anchor passed its own test before it was used (`store/eval/rubric-2027-01/`). Version 0.6 asks first whether a paper is a study or guidance, and gives guidance no score. No mark, and no rule for making a score from the marks, has changed.

The editor, 10 November 2026: *"We need a process, that evidence is actually graded and linked against, like 10 metrics that each evidence is reviewed against (which must include the corpus context and baseline), like a star ranking. Strong signal, strong evidence."* In December 2026 he said what a reader should see: something like a video game review, with each part scored and then an overall score, so that people see at once what is good about a paper and what is not. And out of ten, not four.

This is that process. Every study is read against ten criteria. Each is marked 0, 1 or 2 against a written anchor, and each mark is justified by a line quoted from the paper. Seven of the ten make two scores out of ten: **can you trust it?** (criteria 1 to 4) and **does it matter to the person?** (6, 7 and 10). The other three (5, 8 and 9) are about our reading and our record, not the study. They are shown beside the scores and add nothing to them.

## Three rules that do not bend

1. **The paper is scored. The care, the service and the domain are not.** A low score says the paper is weak or says little about the person. It says nothing about whether the care works.
2. **Scores are never added up across papers.** No domain totals, no averages, no table comparing domains, no trend line of scores. Nor are they turned into how sure we are of a claim: that was tried on 26 December 2026 and failed its test (`docs/method/CLAIM-RULE.md`).
3. **The two scores are shown side by side and never combined.** A sound study can say nothing about the person, and a study that asked the person can prove little. One number would hide which it is.

## Before anything else: is it a study or guidance?

The ten criteria ask how a study was done: who was in it, what was compared, how sure the figures are. A guideline or a consensus statement did none of that. It says what an organisation or a panel recommends, from studies that others have done and from its own judgement. Marked as a study it gets nothing for criterion 1, which holds trust at 4 however well it was made. The number would say only that it is not a study.

- **Guidance** sets out what people or services should do, in the name of an organisation, a society or a panel: a clinical guideline, a consensus or position statement, a standard, a set of expert recommendations. It has no marks and no score, and it is linked to no baseline claim. A recommendation is a judgement on the evidence, not a new test of it.
- **A study** is everything else. That includes a study of guidelines (how well they are followed, how they were made, what they say), a review that ends with its authors' own advice, a summary of other people's guidelines, a survey of what experts think, and one author's opinion.

Each reader answers this before any other question and quotes the line that shows it. **If either says guidance, the paper has no score:** a number that may be wrong is worse than none. An article this publication labels Guidance is left out before the readers see it.

From 10 November to 30 December 2026 nothing here asked this, though from 15 November the public page said that guidance was not scored. Four guidelines and consensus statements were given 1 out of 10 for trust (`docs/audits/guideline-appraisal-2026-12.md`). Their old marks are kept in the ledger, under `guidance`.

## Before scoring: what kind of question does the paper answer?

Pick one. The anchors for criterion 1 depend on it. Use the aim the paper states. If it states more than one, or none, take the first that fits in the order below. A link between something that is not a treatment or a service (age, frailty, deprivation, where a person died) and an outcome is **prognosis**, not effect.

- **Effect:** does a treatment, service or way of organising care change an outcome?
- **Prognosis:** what happens to people, or what predicts what happens?
- **Practice:** how often something is done, or how provision stands.
- **Experience:** what people receiving or giving care say about it.
- **Measurement:** how something is defined or measured, or how well a tool performs.

## Two rules for every criterion

- **The lead result.** Criteria 3, 4 and 10 are read on one result: the one the paper names as its primary outcome, or, where it names none, the first finding its own conclusion states. Not the most favourable, and not a description of the sample.
- **When two clauses of an anchor both fit, the lower mark stands.**

## Can you trust it?

### 1. Design fits the question

| Question | 2 | 1 | 0 |
|---|---|---|---|
| Effect | Randomised trial, or a review pooling randomised trials | Comparison group without randomisation (cohort with controls, before-and-after with a control, interrupted time series), or a review mixing designs | No comparison group, a simple before-and-after, a cross-sectional study, or a narrative review |
| Prognosis | Prospective cohort, or a review of cohorts | Retrospective cohort or registry | Cross-sectional study or case series |
| Practice | National audit, census or whole-population registry | Survey or sample across several sites | One site, or a convenience sample |
| Experience | Review of qualitative studies, or a validated questionnaire in a defined sample | One qualitative study with a stated method | Method not stated |
| Measurement | Systematic review of measures, or a tool validated against an outcome in more than one sample | One validation study | A proposal with no validation |

Edge cases. A scoping review, or a review that does not say how studies were chosen, is a narrative review. A review of randomised trials that does not pool them still scores 2 for effect. A registry kept prospectively but analysed afterwards is a retrospective cohort. A scoping review of qualitative studies scores 1 for experience. For practice, a systematic review of how care is provided scores 1, and a scoping, narrative or document review scores 0.

### 2. Risk of bias, as the paper reports it

- **2:** The paper reports protections and they are adequate. For a trial: concealed allocation, blinded outcome assessment or an objective outcome, and low loss to follow-up. For a review: it rates most included studies at low risk. For an observational study: adjustment for the main confounders and at least one sensitivity analysis.
- **1:** Some protections reported, or the review rates its studies as mixed or "some concerns". **A randomised trial that says nothing either way scores 1.**
- **0:** The paper or review reports high risk; or the comparison is unadjusted; or **a non-randomised study says nothing that allows a judgement.**

A review that assessed bias but whose result is not in what was read scores 1 if its studies are randomised and 0 if not. A review that did not assess bias scores 0. A model or a test-accuracy study scores 1 only if it reports a sensitivity analysis or validation in a second sample; otherwise 0. An abstract that names a bias tool or GRADE counts as "assessed, result not in what was read"; one that names neither counts as not assessed.

**Practice and experience are asked by how the study found out.** The anchors above were written for trials, and gave an interview or a national count nothing for the protections it does have.

| How it found out | What can make it wrong | 2 | 1 | 0 |
|---|---|---|---|---|
| Counting | Who or what is missing from the count | A whole country or system, or at least 90% of it, and it says how the records were checked | A whole country or system, or at least 60% of it | Less than that, or it does not say |
| Asking by questionnaire | Who did not answer | At least 60% answered, and those who did are compared with those who did not | One of the two | Neither |
| Interviews | Who was not heard, and whose reading of them this is | It says how people were chosen and who is missing, and more than one person did the analysis or those interviewed checked it | Some of this | None of it |
| Reviewing other studies | Weak studies counted like strong ones | It weighed its studies, and most were sound | It weighed them, and the result is mixed or not in what was read | It did not weigh them, or found few of them sound |
| Comparing groups | They differed for another reason, or people were lost | It adjusts for the main differences and repeats the analysis another way | One of the two | Neither, or it does not say |
| Expert view | No study stands behind it | | | Always |

### 3. Precision

Read the result the paper leads on.

- **2:** The 95% interval excludes no effect and the study has at least 400 participants (for a review, across its studies). For a practice or prognosis paper: at least 1,000 people, or national coverage. For a finding of no difference: the interval is narrow enough that the authors can rule out an important effect, and say so.
- **1:** The interval excludes no effect but there are fewer than 400 participants; or only a p-value below 0.05 is given; or a finding of no difference that cannot rule out an important effect. For practice or prognosis: 100 to 999 people.
- **0:** The paper claims an effect whose interval includes no effect; or gives no interval and no p-value; or has fewer than 100 participants. Qualitative studies score 1 when the sample and how it was reached are described, otherwise 0.

Participants are people. A survey of hospitals, services or countries scores 1 with 30 or more responding units and 0 below that. A paper that gives no quantity for its lead result scores 0. A review is counted in participants where it gives them; where it gives only its number of studies, 30 or more studies score 1 and fewer score 0. For practice and prognosis papers the size rule applies whether or not an interval is given; an effect paper needs the interval.

### 4. Consistency

- **2:** A review reporting low or moderate heterogeneity (I² below 50%), or a finding the paper shows has been repeated in at least two independent studies.
- **1:** A single study with no stated replication; or a review with I² from 50% to 75%; or a review that does not report heterogeneity.
- **0:** I² above 75%; a prediction interval that includes no effect; or the authors report that studies conflict.

Where no I² is given, the authors' word decides: "low" is 2, "moderate" is 1, "substantial", "considerable" or "high" is 0. A review of qualitative studies scores 2 when it reports the lead theme in most of its studies, otherwise 1. The authors' word counts only when it describes disagreement between pooled estimates. Where a review reports that practice or reporting varies between places, that is its finding, not heterogeneity, and it scores 1.

## Does it matter to the person?

### 6. Population and setting

Two tests: (a) the people studied are older adults (mean age 65 or over, or described as older or frail) or, for palliative care, people with life-limiting illness; (b) the setting is the NHS or a comparable universal health system.

- **2:** Both. **1:** One. **0:** Neither, or not stated.

For test (b) the countries that count are the United Kingdom, Ireland, the countries of the European Union and European Economic Area, Switzerland, Canada, Australia, New Zealand, Japan, South Korea, Taiwan and Israel. The United States does not. A review meets (b) only if it says most of its studies come from those countries.

### 7. Was the person asked?

This is where value-added time enters: as one criterion among ten, in three plain steps. The direction of the result does not matter. A trial that asked about quality of life and found no difference scores 2.

- **2:** The paper measured the person's own judgement of their life or health as a whole (quality of life, well-being, goals met, self-rated health, a preference the person stated and judged), and reports the result.
- **1:** The paper measured something the person lives through but did not ask their judgement: symptoms, daily function, harms, survival, where they were cared for or died.
- **0:** Only measures that serve the system: length of stay, readmission, cost, activity, documentation, the accuracy of a tool.

What counts as 2: a quality-of-life or well-being questionnaire the person answered, including one specific to their condition; goals the person set; self-rated health; a qualitative study that interviewed the people receiving the care. What is only 1: satisfaction with a service or a preference for one service over another; anything reported by a relative, carer or clinician on the person's behalf; a performance test. A study that interviewed only staff, or a review of measures or barriers in which nobody was asked anything, scores 0. Quality of life or self-rated health measured only as something a tool is tested against scores 1. A workshop or mixed group scores 2 only where people receiving the care are at least a quarter of those taking part, 1 where some are, and 0 where none are.

### 10. Size that matters

- **2:** The effect is stated in absolute or standard terms and is large or stated to be clinically important: a relative risk of 0.75 or below, or 1.33 or above; a standardised difference of 0.5 or more; an absolute difference of 10 percentage points or more; or it meets a stated minimal important difference. For a finding of no difference: the interval rules out an effect of that size.
- **1:** An effect is detectable but smaller than those thresholds, or its importance is not stated; or a finding of no difference that cannot rule out an important effect.
- **0:** No size is reported. Qualitative studies score 1 when the finding is reported across most participants, otherwise 0.

Other measures. A hazard ratio is read as a relative risk. An odds ratio of 0.67 or below, or 1.5 or above, scores 2. A tool's discrimination (AUROC) of 0.80 or more scores 2, 0.70 to 0.79 scores 1, and below 0.70 scores 0. For a practice paper, a gap of 10 percentage points or more between what is done and a stated standard scores 2; a proportion with no standard to compare scores 1; a count with no denominator scores 0.

**Size counts no further than the study can show.** In a study of effect, this criterion counts toward the score no higher than criterion 1: a large difference means little where nothing shows that the care caused it. The mark itself is recorded as found.

## About our reading and our record, not the study

### 5. How we read it

- **2:** Full text read, and every figure we quote checked against it.
- **1:** Abstract only, carrying at least one estimate or proportion for the lead result.
- **0:** An abstract with only sample sizes or p-values, or a report of the paper by someone else.

### 8. Against the baseline

The scorer names one baseline claim by its id, or `NONE`, and picks one relation. The score follows from the relation; it is not chosen separately.

Compare the paper with the claim **on the outcome the claim names**.

| Relation | When | Score |
|---|---|---|
| `contradicts` | Same care or exposure, same outcome, and the paper finds the opposite: an effect where the claim says none, none where the claim says one, or the other direction. The paper's design is at least as strong as the claim's evidence. | 2 |
| `qualifies` | As above, but the paper's design is weaker than the claim's evidence; or the paper agrees in direction but shows the claim holds only for some people, settings or conditions. | 2 |
| `answers_open` | The named claim is in the baseline's open questions and the paper reports a result on it. | 2 |
| `confirms` | Same care or exposure, same outcome, same direction. | 1 |
| `bears_on` | The paper is about the care the claim names but does not test the claim: how often it is provided, what it costs, how people experience it. | 1 |
| `new_ground` | `NONE`. The paper is within a covered domain, on ground no baseline claim covers. | 1 |
| `out_of_scope` | `NONE`. Outside the three domains. | 0 |

A paper is within a covered domain when its care is acute or urgent care, palliative care, or rehabilitation and therapy, and the people studied include older adults or people with life-limiting illness. A paper that does not state the age of the people studied is within the domain when its care is one of those three kinds. It is out of scope only when it states a population that leaves older adults out: children, maternity, or adults chosen because they are employed or of working age. Care in the community aimed at older people with frailty (prevention, screening, primary care, support at home) is within acute frailty when the paper measures admission, function or frailty. `answers_open` needs a comparison group testing the open question's own comparison; a result on it without one is `bears_on`.

### 9. Against the corpus

Checked against what the publication has already published.

- **2:** Nothing already published is about this care or exposure in this group of people.
- **1:** Something already published is, whatever outcome it reported, and this paper is independent of it.
- **0:** The same study or dataset has already been published here, or this is a review of studies already reported.

"This care" is the kind of intervention or service (balance exercise, hospital at home, telerehabilitation). "This group" is the condition or need it is given for (risk of falls, stroke, low back pain). An earlier item on the same kind of care for the same condition counts, whatever its design, setting or outcome. An earlier item on a different condition, or on a different kind of care for the same condition, does not. The same paper published here before, under any title, scores 0.

## From marks to the two scores

`scripts/rubric_score.py` does this; no reader does.

1. **Add the marks and set them out of ten**, rounded to the nearest whole number, halves up. Trust has four parts (criteria 1 to 4); what matters has three (6, 7 and 10, the last capped by criterion 1 in a study of effect).
2. **Then let no strength hide a flaw.** Criteria 1 and 2 decide trust, and criterion 7 decides what matters. A 0 on a part that decides holds the score at 4. A 1 on one of those, or a 0 on any other part, holds it at 7.
3. **The bands:** strong is 8 to 10, moderate 5 to 7, weak 0 to 4. So strong means full marks on every part that decides and no 0 anywhere else.

## What is shown

- The two scores, each with one line on what its band means, and what is good and what is weak about the paper by name.
- Every criterion on request, with its mark, what that mark means, and the quoted line behind it.
- Beside the scores: whether the paper was read in full, the claim it bears on and what it does to it (contradicts, narrows, answers an open question, confirms, is about the same care, or is new ground), and whether it was published here before.

## How it is kept honest

- Every paper is scored twice, by two passes that cannot see each other and run on different models. Where they differ on a criterion, the lower mark stands and the difference is shown.
- A mark with no quoted line is not a mark.
- Every score carries the day it was made and the version number at the top of this page, which `evidence_ledger.py` copies onto it. A score that changed can then be told from rules that changed.
- The rubric is tested before it is used, and the test can fail.

## The tests, and their pass mark, fixed before each was run

**The pass mark** is the same for every test. The rubric passes if all three hold:

1. On at least seven of the tested criteria, the two passes give the same mark for at least 70% of papers.
2. The two passes put the paper in the same band (strong, moderate, weak) for at least 75% of papers, on each score separately.
3. Where either pass names a baseline claim, both name the same claim for at least 60% of papers.

If a test fails, the anchors that failed are rewritten and the test is run again on different papers. If it fails twice running, the editor is told the rubric is not objective enough to publish.

**Test 1, version 0.1, 10 November 2026: passed.** Twenty papers from the three domains, scored twice, blind, from PubMed abstracts. Criterion 5 was fixed and left out. Record: `store/eval/rubric-2026-11/`. It also showed what a pass does not: from abstracts the evidence rating barely separated papers, criterion 8 agreed little better than chance, and both passes made the same mistake on criterion 7.

**Test 2, version 0.2.** Acute frailty papers not used in test 1, read in full text wherever PubMed Central holds it and from the abstract otherwise, scored twice, blind, on different models. In both tests the scores were still two totals of five criteria each, called evidence and signal. All ten criteria were tested. Two further questions were reported beside the pass mark, because test 1 raised them and the pass mark does not ask them:

- on criterion 8, do the two passes choose the same relation, and is agreement better than chance (kappa of 0.6 or more)?
- do papers read in full spread across the evidence bands, or still sit in one?

Record: `store/eval/rubric-2026-11-test2/`.

**Test of version 0.5, 26 December 2026: passed.** Only criterion 2 has a new anchor, so only it was read again: the 45 papers on practice and experience, by two readers of different models who could not see each other's work. They gave the same mark on 37 (82%, against 70% needed) and the same band for trust on 35 (78%, against 75% needed). The new way of making the scores was also tried on 69 papers about effect it had never seen: two blind readings gave the same band for trust on 55 (80%). Record: `store/eval/rubric-2027-01/`. What it did not test: the weekly fact sheet asks for yes or no on every fact, where the test let a reader leave one out. The calibration of January 2027 tests that.

**Test of version 0.6, 31 December 2026: passed.** The one new question, whether a paper is a study or guidance, was asked of 30 papers by two readers of different models who could not see each other's work. All 11 that are guidance came out with no score (11 needed), all 19 studies kept theirs (18 needed), and the two readers agreed on all 30 (27 needed). Record: `store/eval/rubric-2027-01-guidance/`. What it did not test: the readers had titles and abstracts, where on a Sunday they have the full paper wherever it is free, and a study's own advice at its end could be taken for guidance there.

## What this does not do

It does not remove judgement. A published evaluation found that an AI model agreed with Cochrane authors on 41% of overall risk-of-bias judgements (Eisele-Metzger et al., 2025). Two passes, written anchors and quoted lines narrow the room for disagreement and make it visible. They do not make the score a measurement.
