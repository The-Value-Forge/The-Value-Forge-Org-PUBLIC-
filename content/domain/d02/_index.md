---
title: Clinical Psychology
domain_code: D02
description: Collaborative care and psychological therapy improve depression in physical illness and later life; antidepressants alone help the oldest little; treating the mind has not been shown to lengthen life; older people are referred at a fraction of their need
archived:
  since: "2026-11"
  note: "Not covered from November 2026, when this publication narrowed to acute frailty, palliative care and therapies. The assessment and evidence below are kept as they stood in October 2026 and will not be re-assessed, but an error found in them is still corrected and listed on the corrections page. Like the other domains, its evidence was read mostly from abstracts and guidelines; unlike them, it will not be re-read against full papers, so an outcome a study reported only in its full text may be recorded here as not measured. The last Signal in this field was published on 13 November 2026."
assessment:
  version: 3
  assessed: '2026-10-21'
  next_review: 2027-01
  prior_versions:
  - version: 2
    assessed: '2026-10-18'
    note: Rewritten on the D02 foundations. The claim that no study links delay to outcome is withdrawn (service-level Talking Therapies data do), and replaced by the narrower statement that no study shows an individual's wait causes a worse outcome. The access and waiting standards are no longer stated, because they could not be read at source. Adds CASPER as the UK trial in older people, the weak antidepressant evidence in older people and in Alzheimer's disease, the null mortality and physical-health findings, and NICE's text read at source
    url: "/assessments/d02-v2/"
  - version: 1
    assessed: '2026-06-18'
    note: Re-assessed under the pattern grading criteria v0.3. Time-to-contact is now stated as a low-confidence hypothesis, as the assessment's own limits section already said; the COINCIDE cost-effectiveness estimate carries its uncertainty, and 'deprived-inclusive', which the paper does not say, is removed; three national figures that could not be verified at source are restated qualitatively
    url: "/assessments/d02-v1/"
foundations:
  built: "2026-10-21"
  record: "https://github.com/The-Value-Forge/tvf-pipeline-spike/blob/main/docs/audits/d02-foundations-2026-10.md"
  titles:
    natural_history: "How common psychological illness is alongside physical illness, and what it does if nothing is done"
    setting_harms: "What illness, intensive care and its treatments do to the mind, and how sure we are it is the cause"
  reading: "Depression and anxiety are common in people with physical illness (about a third after a stroke, one in five in heart failure, up to two in five in hospital cancer care) and they go with worse outcomes: depression after a heart attack is associated with roughly double the risk of death within two years, and depression alongside a chronic disease is associated with the worst health of any combination measured. In older people, depression tends to persist or return: two years on, a third are well, a third still depressed and a fifth have died. General practitioners recognise about half of it. The treatments work, modestly: collaborative care, in which a care manager coordinates psychological treatment and medication with the person's doctor, improves depression in 79 trials, including a UK trial in people aged 65 and over; psychological therapy works in later life; antidepressants work in physical illness, but in older people their benefit over placebo is small and in Alzheimer's disease two common drugs did no better than placebo while causing more adverse effects. What does not follow is that treating the mind changes survival: psychological treatment after heart disease does not reduce deaths overall. England measures psychological therapy outcomes for nearly everyone it treats, which almost no other country does, and services with shorter waits get better results, though that is a finding about services rather than individuals. Older people are referred far less often than younger adults and do as well or better once they are."
  natural_history:
    - id: D02-natural_history-0
      claim: "Depression is common alongside chronic physical illness and is associated with a larger decrement in health than the physical diseases themselves: people with depression and a chronic disease have the worst health of any group measured."
      claim_type: natural_history
      confidence: moderate
      outcome: "Health status"
      evidence: "WHO World Health Surveys, 245,404 adults in 60 countries: 9.3% to 23.0% of people with angina, arthritis, asthma or diabetes had comorbid depression, significantly more than among people without a chronic physical disease (the one-year prevalence of depression alone in the whole sample was 3.2%); depression produced the largest decrement in health scores (Moussavi et al., 2007). Cross-sectional, self-reported, consistent across countries."
      pmids: ["17826170"]
    - id: D02-natural_history-1
      claim: "About a third of people develop depression after a stroke, a fifth of people with heart failure have clinically significant depression, rising to two in five in the most severe heart failure, and between a quarter and two fifths of people in hospital cancer and palliative care have a mood disorder."
      claim_type: natural_history
      confidence: moderate
      outcome: "Prevalence"
      evidence: "Stroke: 61 studies, 25,488 people, 31% (28% to 35%), unchanged since 2005 (Hackett and Pickles, 2014). Heart failure: 36 studies, 21.5%, 11% in NYHA class I and 42% in class IV, 19.3% by interview and 33.6% by questionnaire (Rutledge et al., 2006). Cancer: 94 interview-based studies, depression by DSM or ICD criteria 16.3% in oncology and 16.5% in palliative care; any mood disorder 29% to 38% (Mitchell et al., 2011)."
      pmids: ["25117911", "17045884", "21251875"]
    - id: D02-natural_history-2
      claim: "Depression after a heart attack goes with roughly double the risk of death and of further cardiac events within two years, an association robust across subgroups, though weaker in more recent studies for cardiac events."
      claim_type: natural_history
      confidence: moderate
      outcome: "Mortality"
      evidence: "29 studies, 16,889 patients: all-cause mortality OR 2.25 (1.73 to 2.93), cardiac mortality OR 2.71, cardiac events OR 1.59, with the odds for cardiac events declining over the years of publication (Meijer et al., 2011). Heart failure: death and secondary events RR 2.1 (1.7 to 2.6) (Rutledge et al., 2006). A prognostic association; it does not show that treating the depression would remove the excess risk, which the trials below test."
      pmids: ["21601716", "17045884"]
    - id: D02-natural_history-3
      claim: "In older people in the community and general practice, depression tends to last or return: two years on, about a third are well, a third are still depressed and a fifth have died. Physical illness and disability go with a worse course, though not consistently."
      claim_type: natural_history
      confidence: moderate
      outcome: "Course of depression"
      evidence: "Meta-analysis of 12 studies: at 24 months 33% well, 33% depressed, 21% dead, with significant heterogeneity; every study had methodological limitations, and physical illness and disability were associated with worse outcomes, but inconsistently so (Cole et al., 1999). Review of 21 cohorts: about one in three follows a chronic course; strong evidence that baseline severity, older age, somatic comorbidity and functional limitation predict persistence in community studies, but general-practice studies gave strong evidence for no factor (Licht-Strunk et al., 2007). Anxiety in later life relapses often and drifts into mixed anxiety and depression (Sami and Nilforooshan, 2014)."
      pmids: ["10450258", "17237495", "25192470"]
    - id: D02-natural_history-4
      claim: "Untreated, a share of depression lifts on its own: in adults in primary care, about a quarter within three months and half within a year, but less often in older adults and in people who have waited for treatment."
      claim_type: natural_history
      confidence: low
      outcome: "Remission without treatment"
      evidence: "19 wait-list and cohort studies: modelled remission 23% at three months, 32% at six and 53% at twelve in adult primary-care samples; older adult and wait-listed samples were less likely to remit (Whiteford et al., 2012). A model built on samples that may over-represent milder depression."
      pmids: ["22883473"]
    - id: D02-natural_history-5
      claim: "General practitioners correctly recognise about half of the depression in their patients, and record a third of it."
      claim_type: system_state
      confidence: moderate
      outcome: "Recognition"
      evidence: "41 studies, 50,371 patients against a structured interview: 47.3% correctly identified, 33.6% recorded in the notes; sensitivity 50.1%, specificity 81.3%; because prevalence is modest, false positives outnumber both missed and identified cases (Mitchell et al., 2009). Accuracy improved with repeated assessment over months."
      pmids: ["19640579"]
  setting_harms:
    - id: D02-setting_harms-0
      claim: "One in five people who survive intensive care has clinically important post-traumatic stress symptoms a year later."
      claim_type: natural_history
      confidence: moderate
      outcome: "Post-traumatic stress"
      evidence: "36 cohorts, 4,260 patients: 17% (10% to 26%) at 7 to 12 months by the stricter threshold, from five studies and 698 patients, and 25% at one to six months (Parker et al., 2015). A frequency from cohorts, imprecise at one year."
      pmids: ["25654178"]
    - id: D02-setting_harms-1
      claim: "Those symptoms are more common in people who had a prior mental health problem, who were given benzodiazepines, or who have early frightening memories of the unit."
      claim_type: exposure_harm
      confidence: low
      outcome: "Post-traumatic stress"
      evidence: "Same review: higher prevalence with comorbid psychopathology, benzodiazepine administration and early memories of frightening ICU experiences; ICU diaries reduced symptoms in European studies (Parker et al., 2015). Observational; prior psychopathology is an obvious confounder of the benzodiazepine link."
      pmids: ["25654178"]
    - id: D02-setting_harms-2
      claim: "In older people with depression, antidepressants are linked to more falls, fractures, low sodium and deaths, with the risks differing by class; the commonly preferred newer drugs carried the higher hazards."
      claim_type: exposure_harm
      confidence: low
      outcome: "Falls, hyponatraemia, death"
      evidence: "60,746 people aged 65 to 100 with new depression in 570 UK practices: SSRIs, falls HR 1.66 and hyponatraemia HR 1.52; the 'other' class (including mirtazapine and venlafaxine), all-cause mortality HR 1.66 and attempted suicide HR 5.16; one-year mortality 7.04% off antidepressants, 10.61% on SSRIs (Coupland et al., 2011). Confounding by indication is likely, as the authors say."
      pmids: ["21810886"]
    - id: D02-setting_harms-3
      claim: "After a stroke, antidepressants used to treat depression are associated with more nervous-system and gut adverse effects than placebo; psychological therapy showed no significant difference in harm."
      claim_type: exposure_harm
      confidence: very_low
      outcome: "Adverse events"
      evidence: "Cochrane, 49 trials: CNS adverse events RR 1.55 (1.12 to 2.15; five trials, 488 participants) and gastrointestinal RR 1.62 with drugs; no excess deaths or adverse events with psychological therapy; all very low certainty (Allida et al., 2020)."
      pmids: ["31989584"]
  settled:
    - id: D02-settled-0
      claim: "Collaborative care improves depression and anxiety, by a small to moderate amount, with the benefit not shown in the very long term. It has been tested inside UK general practice, in older people with subthreshold depression and in adults with depression and diabetes or heart disease, with modest effects."
      claim_type: effect
      confidence: moderate
      outcome: "Depression"
      evidence: "Cochrane, 79 trials, 24,308 participants: depression SMD −0.34 short term, −0.35 long term, not significant very long term (RR 1.12, 0.98 to 1.27); anxiety SMD −0.30 (Archer et al., 2012). In older people, IMPACT, 1,801 patients aged 60 or over: 45% against 19% had their symptoms halved at 12 months (OR 3.45) (Unützer et al., 2002). CASPER, 705 people aged 65 or over (mean 77) with subthreshold depression in 32 UK practices: PHQ-9 −1.31 at four months, of uncertain clinical importance, and −1.33 at 12 months; case-level depression at 12 months 15.7% against 27.8% (RR 0.65); loss to follow-up 24% against 10%; £9,633 per QALY (Gilbody et al., 2017; Lewis et al., 2017). In 36 NHS practices in a deprived population with many conditions, mean age 58.5, COINCIDE: depression effect size 0.30, below the prespecified target, with no difference in quality of life (Coventry et al., 2015). Graded moderate: consistent, small to moderate, with variable risk of bias and differential attrition in the older-people trial."
      pmids: ["23076925", "12472325", "28241357", "28248154", "25687344"]
      vat:
        reaches: person
        person: shown
        person_confidence: low
        cost: unmeasured
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "Depression and anxiety symptoms fell with collaborative care across 79 trials and in older people (IMPACT, CASPER); mental health quality of life improved as a secondary outcome in the Cochrane review and quality of life improved in IMPACT, at low certainty, while COINCIDE and physical quality of life showed no gain and CASPER's QALYs are not counted; COINCIDE's population was deprived but not selected for deprivation, and the older-people trials select by age, not frailty."
        falsifier: "An adequately powered trial or updated review finding no difference in depressive symptoms between collaborative and usual care in older people in UK general practice."
    - id: D02-settled-1
      claim: "In people with depression and a chronic physical illness, collaborative care also improves physical illness burden a little."
      claim_type: effect
      confidence: low
      outcome: "Physical illness burden"
      evidence: "20 trials, 4,774 patients: illness burden OR 1.64 (1.47 to 1.83), d = 0.27; best physical results in hypertension (van Eck van der Sluijs et al., 2017). The Cochrane review found less evidence of benefit in physical quality of life (Archer et al., 2012), COINCIDE found none (Coventry et al., 2015), and psychological treatment in heart disease did not improve physical health-related quality of life (Ski et al., 2025). In type 2 diabetes, psychological treatment lowers HbA1c by about 0.33%, which its authors call minimal clinical benefit (Winkley et al., 2020). Graded low for inconsistency across reviews."
      pmids: ["28957682", "23076925", "25687344", "39172083", "32568666"]
      vat:
        reaches: process
        person: not_shown
        person_confidence: low
        cost: unmeasured
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "A composite of physical illness burden improved a little (OR 1.64, d = 0.27), read as process because the abstract does not name its components, and HbA1c fell by about 0.33%; physical quality of life showed little or no benefit in the Cochrane review, COINCIDE and the 2025 heart disease review, and the type 2 diabetes review's quality-of-life gain is for psychological treatments generally."
        falsifier: "A review of trials in comorbid depression finding no difference in physical symptoms or physical illness outcomes between collaborative and usual care."
    - id: D02-settled-2
      claim: "Psychological therapy treats depression in older people; cognitive behavioural and problem-solving therapy are best established."
      claim_type: effect
      confidence: moderate
      outcome: "Depression"
      evidence: "44 studies: g = 0.64 (0.47 to 0.80) against control, number needed to treat 3, with an effect of g = 0.27 maintained at six months or more; smaller effects in higher-quality trials and against usual care rather than a waiting list (Cuijpers et al., 2014). Across 562 trials of all ages, effects in low-risk-of-bias trials are significantly smaller, and older people are a shrinking share of trials (Cuijpers et al., 2023). In routine NHS services, older adults were more likely than working-age adults to recover reliably (OR 1.33), an observational comparison (Saunders et al., 2021)."
      pmids: ["24973043", "37971844", "34274792"]
      vat:
        reaches: harm
        person: unmeasured
        cost: unmeasured
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "Depressive symptoms fell with psychological therapy in later life (g = 0.64; 0.27 at six months or more), with smaller effects in higher-quality trials and against usual care, and older adults recovered reliably more often in routine services; the abstracts read report no quality-of-life or other person-judged outcome."
        falsifier: "Low-risk-of-bias trials against usual care in people aged 65 or over finding no difference in depressive symptoms."
    - id: D02-settled-3
      claim: "Antidepressants treat depression in people with physical illness better than placebo, though the size is probably inflated by publication bias."
      claim_type: effect
      confidence: moderate
      outcome: "Depression response"
      evidence: "Cochrane, 51 trials, 3,603 participants: response at 6 to 8 weeks OR 2.33 (1.80 to 3.00), 25 trials; more dropouts, dry mouth and sexual dysfunction than placebo; the authors judge publication and reporting bias likely exaggerated the effect (Rayner et al., 2010). After stroke, fewer people still met criteria for depression with drugs (RR 0.70) or psychological therapy (RR 0.77), very low certainty (Allida et al., 2020)."
      pmids: ["20238354", "31989584"]
      vat:
        reaches: harm
        person: unmeasured
        cost: unmeasured
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "Response at 6 to 8 weeks improved against placebo (OR 2.33), and after stroke fewer people still met criteria for depression, very low certainty; dropouts, dry mouth, sexual dysfunction and central nervous system and gastrointestinal adverse events were more common with drugs, and no quality-of-life result is reported in the abstracts; adverse effects are read as harm, not cost, and the time the treatment itself takes was not reported, so cost is unmeasured."
        falsifier: "A placebo-controlled trial or review free of publication bias finding no difference in depression response in people with physical illness."
    - id: D02-settled-4
      claim: "In older people the benefit of antidepressants over placebo is small, concentrated in long-standing, more severe depression; in depression with Alzheimer's disease, two commonly used drugs did no better than placebo and caused more adverse reactions."
      claim_type: effect
      confidence: moderate
      outcome: "Depression response"
      evidence: "Ten trials in people aged 60 or over: response 44.4% against 34.7%, OR 1.40 (1.24 to 1.57), with significant heterogeneity (Nelson et al., 2008). In trials restricted to people aged 65 or over, antidepressants were not significantly better than placebo (Tedeschini et al., 2011). Patient-level data from seven trials: a robust difference only where illness had lasted over ten years and was moderate to severe (number needed to treat 4), otherwise 46.3% against 41.5% (Nelson et al., 2013). HTA-SADD, 326 people with Alzheimer's disease and depression in nine English centres: sertraline and mirtazapine no better than placebo at 13 or 39 weeks, adverse reactions 43% and 41% against 26% (Banerjee et al., 2011). Moderate: consistent, from placebo-controlled trials."
      pmids: ["18591576", "22244025", "23598969", "21764118"]
      vat:
        reaches: harm
        person: unmeasured
        cost: unmeasured
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "Response rose modestly against placebo in people aged 60 or over (44.4% against 34.7%), not significantly in trials restricted to 65 or over, and not at all in Alzheimer's disease, where adverse reactions were more common with sertraline and mirtazapine than with placebo; no person-judged outcome is reported; adverse effects are read as harm, not cost, and the time the treatment itself takes was not reported, so cost is unmeasured."
        falsifier: "A placebo-controlled trial in people aged 65 or over with depression of short duration finding a clinically meaningful difference in response."
    - id: D02-settled-5
      claim: "After coronary heart disease, psychological treatment may ease depression and anxiety, with considerable uncertainty, but does not reduce deaths overall."
      claim_type: effect
      confidence: moderate
      outcome: "Mortality and mood"
      evidence: "Cochrane, 35 trials, 10,703 people: total mortality RR 0.90 (0.77 to 1.05), moderate quality; cardiac mortality RR 0.79 (0.63 to 0.98), low quality with small-study bias; depression SMD −0.27 and anxiety SMD −0.24, low; stress very low; trial participants had mean ages of 53 to 67 and were mostly men (Richards et al., 2017). A 2025 Cochrane update across coronary disease, heart failure and atrial fibrillation, 21 trials: depression SMD −0.36 and anxiety −0.57, no effect on physical quality of life, all-cause mortality or major cardiovascular events, high heterogeneity (Ski et al., 2025). Graded moderate for the null on mortality; low for mood."
      pmids: ["28452408", "39172083"]
      vat:
        reaches: person
        person: shown
        person_confidence: low
        cost: unmeasured
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "Total mortality did not fall (RR 0.90, 0.77 to 1.05, moderate quality); cardiac mortality, depression and anxiety improved at low quality; the 2025 update found better mental health-related quality of life (SMD 0.63, with high heterogeneity), read as shown at low certainty, but no change in physical health-related quality of life, all-cause mortality or major cardiovascular events."
        falsifier: "A large trial of psychological treatment after coronary heart disease finding a reduction in total mortality."
    - id: D02-settled-6
      claim: "A structured coping programme for family carers of people with dementia, delivered by supervised psychology graduates, reduces carers' anxiety and depression, at a cost not significantly different from usual care."
      claim_type: effect
      confidence: moderate
      outcome: "Carer mental health"
      evidence: "START, pragmatic trial in four UK dementia services, 260 carers: anxiety and depression score −1.80 (−3.29 to −0.31) over eight months, case-level depression OR 0.24, carers' quality of life better; no effect on the quality of life of the person with dementia (Livingston et al., 2013). Costs £252 higher (−28 to 565), not significantly different; greater than 99% probability of cost-effectiveness at £30,000 per QALY (Knapp et al., 2013). One trial, well run."
      pmids: ["24162942", "24162943"]
      vat:
        reaches: none
        person: not_shown
        person_confidence: moderate
        cost: unmeasured
        accompanied: unmeasured
        carers: measured
        equity: unstratified
        note: "Carers' anxiety and depression scores and case-level depression fell and carers' quality of life rose over eight months; the quality of life of the person with dementia did not differ, and health and social care costs were not significantly different."
        falsifier: "A replication trial finding no difference in carers' anxiety and depression scores between the coping programme and usual care."
    - id: D02-settled-7
      claim: "In mild to moderate dementia, group cognitive stimulation brings a small, short-term gain in cognition, and individual cognitive rehabilitation substantially helps people achieve the everyday goals it targets."
      claim_type: effect
      confidence: moderate
      outcome: "Cognition, goal attainment"
      evidence: "Cognitive stimulation, 37 trials, 2,766 people: cognition SMD 0.40 (0.25 to 0.55), moderate quality; MMSE +1.99; small gains in quality of life, high-quality evidence for better communication and social interaction, with high inconsistency (Woods et al., 2023). Cognitive rehabilitation, six trials, 1,702 people: large effects on goal attainment (SMD 1.46 self-rated), high certainty, largely driven by one large trial; little effect on general function (Kudlicka et al., 2023)."
      pmids: ["39804128", "37389428"]
      vat:
        reaches: person
        person: shown
        person_confidence: moderate
        cost: unmeasured
        accompanied: unmeasured
        carers: measured
        equity: unstratified
        note: "Self-rated attainment of the everyday goals targeted by cognitive rehabilitation improved substantially (SMD 1.46, high certainty, largely one trial), and cognitive stimulation improved cognition (SMD 0.40) and self-reported quality of life slightly (SMD 0.25); general function did not improve with rehabilitation, and carers' mood showed little or no difference with stimulation."
        falsifier: "A further large trial of cognitive rehabilitation finding no difference in self-rated goal attainment, or a review finding no cognitive gain from stimulation."
    - id: D02-settled-8
      claim: "For chronic pain, cognitive behavioural therapy has small benefits for pain, disability and distress compared with usual care, and very small benefits compared with other active treatments."
      claim_type: effect
      confidence: moderate
      outcome: "Pain, disability, distress"
      evidence: "Cochrane, 75 trials, 9,401 participants: against usual care, pain SMD −0.22 and distress −0.34 (moderate), disability −0.32 (low); against active controls, SMD −0.09 to −0.12; effects largely maintained at follow-up against usual care; adults generally, not older people specifically (Williams et al., 2020)."
      pmids: ["32794606"]
      vat:
        reaches: harm
        person: unmeasured
        cost: unmeasured
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "Against usual care, pain (SMD -0.22), disability and distress fell slightly with cognitive behavioural therapy, with very small effects against active controls; adverse events were inadequately recorded and no quality-of-life outcome is reported in the abstract."
        falsifier: "Low-risk-of-bias trials finding no difference in pain, disability or distress between cognitive behavioural therapy and usual care."
  experience:
    - id: D02-experience-0
      claim: "Older people often see depression as a normal reaction to ageing and hard times, prefer to manage milder symptoms themselves while seeing professional help as sometimes necessary for more severe depression, and weigh treatment against trust, familiarity, fear of harm, stigma and ageism."
      claim_type: experience
      confidence: moderate
      outcome: "Help-seeking"
      evidence: "Thematic synthesis of 11 qualitative studies of community-dwelling older adults with depression not in treatment (Nair et al., 2020). The authors suggest offering help in familiar places and discussing treatment in terms of people's own experience."
      pmids: ["31115449"]
    - id: D02-experience-1
      claim: "Family carers of stroke survivors describe a heavy daily, psychological and relational burden, lost social life, sudden emotional outbursts and constant vigilance, and long-term unmet needs for information, emotional support and access to services after discharge."
      claim_type: experience
      confidence: moderate
      outcome: "Carer burden"
      evidence: "Meta-synthesis of eight recent qualitative studies, 139 carers in five countries (Zou et al., 2026), and a mixed review of 13 studies of carers at least three months after discharge (Denham et al., 2020). Consistent with each other; not specific to older carers."
      pmids: ["42696967", "32393074"]
  standards:
    - name: "NHS Talking Therapies (formerly IAPT): national outcome reporting"
      claim_type: system_state
      body: "NHS England"
      year: 2008
      status: "National service with a published recovery standard of 50%, and access and waiting standards"
      asks: "Recovery for at least half of those who complete treatment. The access and waiting-time standards (the share treated within 6 and within 18 weeks) are described in the v2 assessment but were not read at source in this session: england.nhs.uk returned nothing."
      measured: "Symptom scores before and after treatment for 98% of patients, published by service (Clark et al., 2017). In one area's service, completion and recovery were lower for younger people and people in deprived areas (Burke et al., 2025)."
      evidence: "Across services, shorter waits, more sessions, fewer missed appointments and a recorded problem descriptor predicted better outcomes; most organisational factors also predicted between-year changes, together explaining 22% to 33% of the variance, though the abstract does not say which; deprivation lowered outcomes, partly offset by these factors (Clark et al., 2017). Service-level and observational; data from 2014–15."
      pmids: ["29224931", "40620069"]
    - name: "Integrated Talking Therapies for people with long-term physical conditions"
      claim_type: system_state
      body: "NHS England"
      year: 2016
      status: "Expansion programme to place psychological therapists in physical-health pathways"
      asks: "Psychological therapy delivered alongside care for long-term physical conditions."
      measured: "No national outcome measure for this group was found. In a stepped-wedge evaluation of 1,096 patients in three English counties, the integrated service went with lower depression (PHQ-9 −6.15) and anxiety scores, £360 less secondary-care spending per person in three months, and more moves into work."
      evidence: "One pragmatic stepped-wedge study of two cohorts, March to August 2017, with difference-in-difference analysis and a three-month horizon (Toffolutti et al., 2021)."
      pmids: ["33771070"]
    - name: "Depression in adults with a chronic physical health problem (CG91); Depression in adults (NG222)"
      claim_type: system_state
      body: "NICE"
      year: 2009
      status: "CG91 published 28 October 2009, last reviewed May 2024; NG222 published 29 June 2022, last reviewed January 2026"
      asks: "Read at source. CG91 places collaborative care within stepped care, at step 3 only where a person has a chronic physical health problem with associated functional impairment, and recommends considering it when moderate to severe depression has not responded to initial high-intensity psychological, drug or combined treatment (1.5.4.1). It warns that SSRIs may cause or worsen hyponatraemia, especially in older people, and that there is no evidence as yet for specific antidepressants in particular physical illnesses. NG222 recommends considering collaborative care for people with depression, particularly older people, those with significant physical health problems or social isolation (1.16.6)."
      measured: "No national measure of collaborative care provision was found."
      evidence: "The recommended model is supported by the trials above, including CASPER in older people."
      sources: ["https://www.nice.org.uk/guidance/cg91/chapter/Recommendations", "https://www.nice.org.uk/guidance/ng222/chapter/Recommendations"]
    - name: "Dementia: assessment, management and support (NG97)"
      claim_type: system_state
      body: "NICE"
      year: 2018
      status: "Published 20 June 2018, last reviewed October 2025"
      asks: "Read at source. For mild to moderate dementia: offer group cognitive stimulation therapy (1.4.2); consider cognitive rehabilitation or occupational therapy (1.4.4); consider psychological treatments for mild to moderate depression or anxiety (1.7.11); do not routinely offer antidepressants for mild to moderate depression unless indicated for a pre-existing severe mental health problem (1.7.12). Offer carers a psychoeducation and skills training intervention (1.11.1)."
      measured: "No national measure of these was found."
      evidence: "Each is consistent with the trials above: cognitive stimulation and rehabilitation, START for carers, and HTA-SADD for antidepressants."
      sources: ["https://www.nice.org.uk/guidance/ng97/chapter/Recommendations"]
    - name: "Psychology embedded in acute and older people's physical health services"
      claim_type: system_state
      body: "No national standard found"
      year: 2026
      status: "No national standard or count was found"
      asks: "Nothing nationally."
      measured: "The size of the psychology workforce in acute hospitals and older people's services could not be verified from any source read in this session, and a PubMed search for a UK survey of it returned nothing."
      evidence: "None found in the sources searched, which were one PubMed query and no grey literature; that is not evidence that none exists."
      sources: ["https://pubmed.ncbi.nlm.nih.gov/?term=psychologists+acute+hospital+inpatients+psychological+care+provision+survey+UK"]
  abroad:
    - id: D02-abroad-0
      country: "United States"
      claim_type: effect
      model: "Collaborative care (a depression care manager, supervised by a psychiatrist, working with the person's primary-care doctor)"
      finding: "In the IMPACT trial in 18 clinics, collaborative care more than doubled the chance of halving depressive symptoms in people aged 60 or over (45% against 19%). In 21 articles on real-world implementation, in adults generally, depression response ranged from 30% to 58% and remission from 19% to 54%, with process measures reported inconsistently."
      confidence: moderate
      pmids: ["12472325", "42210094"]
      vat:
        reaches: person
        person: shown
        person_confidence: low
        cost: unmeasured
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "In IMPACT symptoms halved for 45% against 19% at 12 months, and quality of life (difference 0.56 on a 0 to 10 scale) and functional impairment also improved, as further outcomes of one trial, so a person-judged gain is shown at low certainty; the real-world review reports depression response and remission only."
        falsifier: "A trial of collaborative care in older primary-care patients finding no difference in depression response against usual care."
    - id: D02-abroad-1
      country: "Norway"
      claim_type: effect
      model: "Prompt Mental Health Care, a service built on England's IAPT model, tested in a randomised trial"
      finding: "In 738 working-age people with anxiety or depression at two sites, the service group was more likely to be in regular work without welfare benefits in 2019 to 2022, two to six years after the 2016–17 trial (OR 1.27 to 1.43), with an estimated benefit-cost ratio of 5.26 (90% interval −1.28 to 11.8) and an 86% probability of being cost-beneficial. The gains were largely explained by the effect on mental health."
      confidence: low
      pmids: ["40719346"]
      vat:
        reaches: process
        person: unmeasured
        cost: unmeasured
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "Being in regular work without welfare benefits two to six years on was more likely with the service (OR 1.27 to 1.43), with some evidence of lower health-care spending and an uncertain benefit-cost ratio; mental health effects are said to explain the gains but are not reported in this abstract, and no person-judged outcome is."
        falsifier: "Registry follow-up of the trial finding no difference in regular work without benefits between the service and usual care."
    - id: D02-abroad-2
      country: "England, as the comparator others copy"
      claim_type: system_state
      model: "Session-by-session outcome measurement for everyone treated, published by service"
      finding: "England is unusual internationally in recording and publishing routine psychological therapy outcomes: pre- and post-treatment scores for 98% of more than 537,000 people a year in the UK. That transparency is what let the service show that waiting time and session number go with outcome at service level."
      confidence: moderate
      pmids: ["29224931"]
  first_principles:
    - belief: "Feeling low is understandable when you are ill or old, so it is not really an illness to treat."
      parts:
        - claim: "Depression in physical illness and later life responds to treatment."
          claim_type: effect
          confidence: moderate
          evidence: "Antidepressants against placebo in physical illness OR 2.33 (Rayner et al., 2010); collaborative care in comorbid illness (van Eck van der Sluijs et al., 2017) and in older people (Gilbody et al., 2017); psychological therapy in later life (Cuijpers et al., 2014). Antidepressants alone are weaker in older people and were no better than placebo in Alzheimer's disease (Nelson et al., 2013; Banerjee et al., 2011), so for older people and dementia this part is low for drugs and moderate for psychological and collaborative care."
          pmids: ["20238354", "28957682", "28241357", "24973043", "23598969", "21764118"]
          vat:
            reaches: harm
            person: unmeasured
            cost: unmeasured
            accompanied: unmeasured
            carers: unmeasured
            equity: unstratified
            note: "Depression response or symptoms improved with antidepressants in physical illness, collaborative care in comorbid illness and in older people, and psychological therapy in later life; drugs did not beat placebo in Alzheimer's disease or in short-duration depression in older people, adverse reactions rose with drugs, and no person-judged outcome is reported in the abstracts read; adverse effects are read as harm, not cost, and the time the treatment itself takes was not reported, so cost is unmeasured."
            falsifier: "Placebo- or usual-care-controlled trials in older people with physical illness finding no difference in depressive symptoms with psychological or collaborative care."
        - claim: "Left alone, it settles."
          claim_type: natural_history
          confidence: moderate
          evidence: "In older people a third are well at two years, a third still depressed and a fifth dead (Cole et al., 1999); older and wait-listed samples remit least on their own (Whiteford et al., 2012)."
          pmids: ["10450258", "22883473"]
        - claim: "Depression in illness goes with worse health beyond the low mood."
          claim_type: natural_history
          confidence: moderate
          evidence: "Associated with the worst health of any combination (Moussavi et al., 2007); post-infarction depression, mortality OR 2.25 (Meijer et al., 2011). Both are associations: they show depression marks worse health, not that it causes all of it."
          pmids: ["17826170", "21601716"]
      verdict: "Understandable is not the same as harmless or untreatable. Depression in illness and old age persists, goes with worse health and responds to treatment, better to psychological and collaborative care than to antidepressants alone in the oldest and in dementia. The intuition is right about one thing, which older people themselves say: many prefer to manage it their own way, so the offer has to fit that."
    - belief: "Treating the mind will improve the body and help people live longer."
      parts:
        - claim: "Treating depression improves physical illness burden."
          claim_type: effect
          confidence: low
          evidence: "Collaborative care, illness burden OR 1.64, d = 0.27 (van Eck van der Sluijs et al., 2017); little benefit in physical quality of life (Archer et al., 2012); none in COINCIDE (Coventry et al., 2015); none in physical quality of life in heart disease (Ski et al., 2025); minimal on HbA1c in type 2 diabetes (Winkley et al., 2020)."
          pmids: ["28957682", "23076925", "25687344", "39172083", "32568666"]
          vat:
            reaches: process
            person: not_shown
            person_confidence: low
            cost: unmeasured
            accompanied: unmeasured
            carers: unmeasured
            equity: unstratified
            note: "A composite of physical illness burden improved a little (OR 1.64, d = 0.27), read as process because the abstract does not name its components, and HbA1c fell by about 0.33%; physical quality of life showed little or no benefit in the Cochrane review, COINCIDE and the 2025 heart disease review, and the type 2 diabetes review's quality-of-life gain is for psychological treatments generally."
            falsifier: "A review of trials in comorbid depression finding no difference in physical symptoms or physical illness outcomes between collaborative and usual care."
        - claim: "Psychological treatment after heart disease saves lives."
          claim_type: effect
          confidence: moderate
          evidence: "Total mortality RR 0.90 (0.77 to 1.05), moderate quality: no reduction (Richards et al., 2017); no effect on all-cause mortality or major cardiovascular events in the 2025 update (Ski et al., 2025)."
          pmids: ["28452408", "39172083"]
          vat:
            reaches: person
            person: shown
            person_confidence: low
            cost: unmeasured
            accompanied: unmeasured
            carers: unmeasured
            equity: unstratified
            note: "Total mortality did not fall (RR 0.90, 0.77 to 1.05, moderate quality); cardiac mortality, depression and anxiety improved at low quality; the 2025 update found better mental health-related quality of life (SMD 0.63, with high heterogeneity), read as shown at low certainty, but no change in physical health-related quality of life, all-cause mortality or major cardiovascular events."
            falsifier: "A large trial of psychological treatment after heart disease finding a reduction in total mortality."
      verdict: "The mind–body link is real as prognosis: depressed people do worse. Treating the depression has not been shown to remove that risk. The case for psychological care rests on how people feel and function, which is well evidenced, not on survival, which is not."
    - belief: "Talking therapies are for younger people; older people don't take to them."
      parts:
        - claim: "Psychological therapy works in later life."
          claim_type: effect
          confidence: moderate
          evidence: "g = 0.64, number needed to treat 3 (Cuijpers et al., 2014)."
          pmids: ["24973043"]
          vat:
            reaches: harm
            person: unmeasured
            cost: unmeasured
            accompanied: unmeasured
            carers: unmeasured
            equity: unstratified
            note: "Depressive symptoms in later life fell with psychological therapy (g = 0.64, number needed to treat 3; 0.27 at six months or more), less in higher-quality trials and against usual care; no person-judged outcome is reported."
            falsifier: "Low-risk-of-bias trials against usual care in people aged 65 or over finding no difference in depressive symptoms."
        - claim: "Older people engage and recover once they reach the service."
          claim_type: system_state
          confidence: moderate
          evidence: "Attendance at first treatment rises with age once referred (Pettit et al., 2017); older adults recover more often, adjusted OR 1.31 (Prina et al., 2014); in more than 100,000 patients in eight services, older adults were more likely to recover reliably (OR 1.33) and less likely to drop out (OR 0.48), with possible selection bias (Saunders et al., 2021). Recorded service outcomes, typed as system state."
          pmids: ["28583944", "24727362", "34274792"]
        - claim: "Older people are referred in proportion to their need."
          claim_type: system_state
          confidence: moderate
          evidence: "Referral as a share of estimated need falls from 22.95% at 20–24 to 6.00% at 70–74 in South West England in 2010–11 (Pettit et al., 2017); older adults were 4% of referrals in the East of England in 2008–10 (Prina et al., 2014); older adults remain under-represented in treatment services (Saunders et al., 2021). Regional and now old."
          pmids: ["28583944", "24727362"]
      verdict: "The intuition is wrong about older people and right about the system. The therapy works and older people do well in it. They are not referred."
    - belief: "The faster people get psychological help, the better they do."
      parts:
        - claim: "Services with shorter waits get better outcomes."
          claim_type: system_state
          confidence: low
          evidence: "Across English services, time waited to start treatment was negatively associated with recovery (Clark et al., 2017); the abstract says most organisational factors also predicted between-year change without naming which. Service-level and observational: it does not show that the same person does better if seen sooner."
          pmids: ["29224931"]
        - claim: "Waiting harms the individual."
          claim_type: exposure_harm
          confidence: very_low
          evidence: "No study isolating an individual's wait in routine services as a cause of a worse outcome was found. Some depression lifts while people wait, though less often in wait-listed and older samples (Whiteford et al., 2012). The one randomised test found, 33 people with major depression in Finland, compared starting psychotherapy at once with a scheduled six-month wait: 18% to 60% of the symptom decline happened during the wait, and after a year of therapy there was no difference except lower anxiety in the group that waited (Ahola et al., 2017). Tiny, and a scheduled wait is not an open-ended one."
          pmids: ["22883473", "27861459"]
      verdict: "There is now service-level evidence that shorter waits go with better results, which the previous assessment said did not exist. It is ecological, and nothing yet shows that any one person's wait is what made the difference. So speed is a plausible lever with a measured association, not a demonstrated effect, and the one tiny randomised test of a scheduled wait found no harm."
  open:
    - id: D02-open-0
      question: "Does psychology embedded in acute physical-health and older people's services change outcomes?"
      claim_type: effect
      confidence: very_low
      evidence: "No trial of embedded acute-hospital psychology was found. The nearest evidence is primary-care collaborative care (Archer et al., 2012), one stepped-wedge study of integrated Talking Therapies (Toffolutti et al., 2021), and trials in physical-health pathways that point both ways: CBT for depression in heart failure, 158 outpatients, remission 46% against 19% with no effect on self-care or physical function (Freedland et al., 2015); a cognitive-behavioural approach delivered by respiratory professionals to 423 people with COPD in 12 NHS trusts, neither clinically effective nor cost-effective (Sohanpal et al., 2024)."
      pmids: ["23076925", "33771070", "26414759", "38229579"]
      vat:
        reaches: harm
        person: not_shown
        person_confidence: very_low
        cost: unmeasured
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "No trial of embedded acute-hospital psychology was among the sources; in the nearest evidence depression fell with heart failure CBT and integrated Talking Therapies, mental and heart failure-related quality of life improved in the heart failure trial while no outcome, quality of life included, differed in the COPD trial, and physical function did not improve; with the two physical-health trials pointing opposite ways on quality of life, person is read at the weakest consistent point, and fewer hospitalisations in one trial are not reported as the person's own days, so cost is unmeasured."
        falsifier: "A trial of psychology embedded in acute or older people's hospital services finding a difference in a person-judged outcome against usual care."
    - id: D02-open-1
      question: "Does the benefit of collaborative care last into the very long term?"
      claim_type: effect
      confidence: low
      evidence: "Not significant in the very long term in the Cochrane review (RR 1.12, 0.98 to 1.27) (Archer et al., 2012); CASPER's authors call for longer follow-up in older people (Lewis et al., 2017)."
      pmids: ["23076925", "28248154"]
      vat:
        reaches: none
        person: unmeasured
        cost: unmeasured
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "The benefit of collaborative care on depression was not significant in the very long term in the Cochrane review (RR 1.12, 0.98 to 1.27); CASPER followed people for 12 months only."
        falsifier: "A trial following people well beyond a year finding depression or quality of life still better with collaborative care than usual care."
    - id: D02-open-2
      question: "What closes the gap between older people's need and their referral?"
      claim_type: effect
      confidence: very_low
      evidence: "The gap is well documented (Pettit et al., 2017; Prina et al., 2014). No intervention tested against it was found; older people's own accounts suggest offering help in familiar settings (Nair et al., 2020)."
      pmids: ["28583944", "24727362", "31115449"]
      vat:
        reaches: none
        person: unmeasured
        cost: unmeasured
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "Referral falls with age against estimated need and older adults were 4% of referrals in one region, while they did as well or better once treated; no intervention to raise referral was tested, and older people's views come from a qualitative synthesis."
        falsifier: "A controlled study finding that an intervention, such as help offered in familiar settings, raised older people's referral or uptake relative to need."
sources:
  - authors: "Hackett ML, Pickles K"
    title: "Part I: frequency of depression after stroke: an updated systematic review and meta-analysis of observational studies"
    container: "International Journal of Stroke : Official Journal of the International Stroke Society"
    year: 2014
    detail: "9(8):1017-25"
    pmid: "25117911"
    doi: "10.1111/ijs.12357"
  - authors: "Rutledge T, Reis VA, Linke SE, et al."
    title: "Depression in heart failure a meta-analytic review of prevalence, intervention effects, and associations with clinical outcomes"
    container: "Journal of the American College of Cardiology"
    year: 2006
    detail: "48(8):1527-37"
    pmid: "17045884"
    doi: "10.1016/j.jacc.2006.06.055"
  - authors: "Mitchell AJ, Chan M, Bhatti H, et al."
    title: "Prevalence of depression, anxiety, and adjustment disorder in oncological, haematological, and palliative-care settings: a meta-analysis of 94 interview-based studies"
    container: "Lancet. Oncology"
    year: 2011
    detail: "12(2):160-74"
    pmid: "21251875"
    doi: "10.1016/S1470-2045(11)70002-X"
  - authors: "Moussavi S, Chatterji S, Verdes E, et al."
    title: "Depression, chronic diseases, and decrements in health: results from the World Health Surveys"
    container: "Lancet"
    year: 2007
    detail: "370(9590):851-8"
    pmid: "17826170"
    doi: "10.1016/S0140-6736(07)61415-9"
  - authors: "Meijer A, Conradi HJ, Bos EH, et al."
    title: "Prognostic association of depression following myocardial infarction with mortality and cardiovascular events: a meta-analysis of 25 years of research"
    container: "General Hospital Psychiatry"
    year: 2011
    detail: "33(3):203-16"
    pmid: "21601716"
    doi: "10.1016/j.genhosppsych.2011.02.007"
  - authors: "Cole MG, Bellavance F, Mansour A"
    title: "Prognosis of depression in elderly community and primary care populations: a systematic review and meta-analysis"
    container: "American Journal of Psychiatry"
    year: 1999
    detail: "156(8):1182-9"
    pmid: "10450258"
    doi: "10.1176/ajp.156.8.1182"
  - authors: "Whiteford HA, Harris MG, McKeon G, et al."
    title: "Estimating remission from untreated major depression: a systematic review and meta-analysis"
    container: "Psychological Medicine"
    year: 2012
    detail: "43(8):1569-85"
    pmid: "22883473"
    doi: "10.1017/S0033291712001717"
  - authors: "Mitchell AJ, Vaze A, Rao S"
    title: "Clinical diagnosis of depression in primary care: a meta-analysis"
    container: "Lancet"
    year: 2009
    detail: "374(9690):609-19"
    pmid: "19640579"
    doi: "10.1016/S0140-6736(09)60879-5"
  - authors: "Parker AM, Sricharoenchai T, Raparla S, et al."
    title: "Posttraumatic stress disorder in critical illness survivors: a metaanalysis"
    container: "Critical Care Medicine"
    year: 2015
    detail: "43(5):1121-9"
    pmid: "25654178"
    doi: "10.1097/CCM.0000000000000882"
  - authors: "Archer J, Bower P, Gilbody S, et al."
    title: "Collaborative care for depression and anxiety problems"
    container: "Cochrane Database of Systematic Reviews"
    year: 2012
    detail: "10(10):CD006525"
    pmid: "23076925"
    doi: "10.1002/14651858.CD006525.pub2"
  - authors: "Unützer J, Katon W, Callahan CM, et al."
    title: "Collaborative care management of late-life depression in the primary care setting: a randomized controlled trial"
    container: "JAMA"
    year: 2002
    detail: "288(22):2836-45"
    pmid: "12472325"
    doi: "10.1001/jama.288.22.2836"
  - authors: "Gilbody S, Lewis H, Adamson J, et al."
    title: "Effect of Collaborative Care vs Usual Care on Depressive Symptoms in Older Adults With Subthreshold Depression: The CASPER Randomized Clinical Trial"
    container: "JAMA"
    year: 2017
    detail: "317(7):728-737"
    pmid: "28241357"
    doi: "10.1001/jama.2017.0130"
  - authors: "Lewis H, Adamson J, Atherton K, et al."
    title: "CollAborative care and active surveillance for Screen-Positive EldeRs with subthreshold depression (CASPER): a multicentred randomised controlled trial of clinical effectiveness and cost-effectiveness"
    container: "Health Technology Assessment"
    year: 2017
    detail: "21(8):1-196"
    pmid: "28248154"
    doi: "10.3310/hta21080"
  - authors: "van Eck van der Sluijs JF, Castelijns H, Eijsbroek V, et al."
    title: "Illness burden and physical outcomes associated with collaborative care in patients with comorbid depressive disorder in chronic medical conditions: A systematic review and meta-analysis"
    container: "General Hospital Psychiatry"
    year: 2017
    detail: "50:1-14"
    pmid: "28957682"
    doi: "10.1016/j.genhosppsych.2017.08.003"
  - authors: "Cuijpers P, Karyotaki E, Pot AM, et al."
    title: "Managing depression in older age: psychological interventions"
    container: "Maturitas"
    year: 2014
    detail: "79(2):160-9"
    pmid: "24973043"
    doi: "10.1016/j.maturitas.2014.05.027"
  - authors: "Saunders R, Buckman JEJ, Stott J, et al."
    title: "Older adults respond better to psychological therapy than working-age adults: evidence from a large sample of mental health service attendees"
    container: "Journal of Affective Disorders"
    year: 2021
    detail: "294:85-93"
    pmid: "34274792"
    doi: "10.1016/j.jad.2021.06.084"
  - authors: "Rayner L, Price A, Evans A, et al."
    title: "Antidepressants for depression in physically ill people"
    container: "Cochrane Database of Systematic Reviews"
    year: 2010
    detail: "2010(3):CD007503"
    pmid: "20238354"
    doi: "10.1002/14651858.CD007503.pub2"
  - authors: "Nelson JC, Delucchi K, Schneider LS"
    title: "Efficacy of second generation antidepressants in late-life depression: a meta-analysis of the evidence"
    container: "American Journal of Geriatric Psychiatry : Official Journal of the American Association for Geriatric Psychiatry"
    year: 2008
    detail: "16(7):558-67"
    pmid: "18591576"
    doi: "10.1097/JGP.0b013e3181693288"
  - authors: "Tedeschini E, Levkovitz Y, Iovieno N, et al."
    title: "Efficacy of antidepressants for late-life depression: a meta-analysis and meta-regression of placebo-controlled randomized trials"
    container: "Journal of Clinical Psychiatry"
    year: 2011
    detail: "72(12):1660-8"
    pmid: "22244025"
    doi: "10.4088/JCP.10r06531"
  - authors: "Nelson JC, Delucchi KL, Schneider LS"
    title: "Moderators of outcome in late-life depression: a patient-level meta-analysis"
    container: "American Journal of Psychiatry"
    year: 2013
    detail: "170(6):651-9"
    pmid: "23598969"
    doi: "10.1176/appi.ajp.2012.12070927"
  - authors: "Banerjee S, Hellier J, Dewey M, et al."
    title: "Sertraline or mirtazapine for depression in dementia (HTA-SADD): a randomised, multicentre, double-blind, placebo-controlled trial"
    container: "Lancet"
    year: 2011
    detail: "378(9789):403-11"
    pmid: "21764118"
    doi: "10.1016/S0140-6736(11)60830-1"
  - authors: "Coupland C, Dhiman P, Morriss R, et al."
    title: "Antidepressant use and risk of adverse outcomes in older people: population based cohort study"
    container: "BMJ"
    year: 2011
    detail: "343:d4551"
    pmid: "21810886"
    doi: "10.1136/bmj.d4551"
  - authors: "Richards SH, Anderson L, Jenkinson CE, et al."
    title: "Psychological interventions for coronary heart disease"
    container: "Cochrane Database of Systematic Reviews"
    year: 2017
    detail: "4(4):CD002902"
    pmid: "28452408"
    doi: "10.1002/14651858.CD002902.pub4"
  - authors: "Ski CF, Taylor RS, McGuigan K, et al."
    title: "Psychological interventions for depression and anxiety in patients with coronary heart disease, heart failure or atrial fibrillation: Cochrane systematic review and meta-analysis"
    container: "European Journal of Cardiovascular Nursing"
    year: 2025
    detail: "24(2):194-204"
    pmid: "39172083"
    doi: "10.1093/eurjcn/zvae113"
  - authors: "Winkley K, Upsher R, Stahl D, et al."
    title: "Psychological interventions to improve self-management of type 1 and type 2 diabetes: a systematic review"
    container: "Health Technology Assessment"
    year: 2020
    detail: "24(28):1-232"
    pmid: "32568666"
    doi: "10.3310/hta24280"
  - authors: "Livingston G, Barber J, Rapaport P, et al."
    title: "Clinical effectiveness of a manual based coping strategy programme (START, STrAtegies for RelaTives) in promoting the mental health of carers of family members with dementia: pragmatic randomised controlled trial"
    container: "BMJ"
    year: 2013
    detail: "347:f6276"
    pmid: "24162942"
    doi: "10.1136/bmj.f6276"
  - authors: "Knapp M, King D, Romeo R, et al."
    title: "Cost effectiveness of a manual based coping strategy programme in promoting the mental health of family carers of people with dementia (the START (STrAtegies for RelaTives) study): a pragmatic randomised controlled trial"
    container: "BMJ"
    year: 2013
    detail: "347:f6342"
    pmid: "24162943"
    doi: "10.1136/bmj.f6342"
  - authors: "Woods B, Rai HK, Elliott E, et al."
    title: "Cognitive stimulation to improve cognitive functioning in people with dementia"
    container: "Cochrane Database of Systematic Reviews"
    year: 2023
    detail: "1(1):CD005562"
    pmid: "39804128"
    doi: "10.1002/14651858.CD005562.pub3"
  - authors: "Kudlicka A, Martyr A, Bahar-Fuchs A, et al."
    title: "Cognitive rehabilitation for people with mild to moderate dementia"
    container: "Cochrane Database of Systematic Reviews"
    year: 2023
    detail: "6(6):CD013388"
    pmid: "37389428"
    doi: "10.1002/14651858.CD013388.pub2"
  - authors: "Nair P, Bhanu C, Frost R, et al."
    title: "A Systematic Review of Older Adults' Attitudes Towards Depression and Its Treatment"
    container: "Gerontologist"
    year: 2020
    detail: "60(1):e93-e104"
    pmid: "31115449"
    doi: "10.1093/geront/gnz048"
  - authors: "Zou W, Zhou W, Li J, et al."
    title: "Exploring family caregivers' experiences of caring for stroke survivors: A systematic review and meta-synthesis"
    container: "Geriatric Nursing"
    year: 2026
    detail: "73:104320"
    pmid: "42696967"
    doi: "10.1016/j.gerinurse.2026.104320"
  - authors: "Denham AMJ, Wynne O, Baker AL, et al."
    title: "The long-term unmet needs of informal carers of stroke survivors at home: a systematic review of qualitative and quantitative studies"
    container: "Disability and Rehabilitation"
    year: 2020
    detail: "44(1):1-12"
    pmid: "32393074"
    doi: "10.1080/09638288.2020.1756470"
  - authors: "Clark DM, Canvin L, Green J, et al."
    title: "Transparency about the outcomes of mental health services (IAPT approach): an analysis of public data"
    container: "Lancet"
    year: 2017
    detail: "391(10121):679-686"
    pmid: "29224931"
    doi: "10.1016/S0140-6736(17)32133-5"
  - authors: "Ahola P, Joensuu M, Knekt P, et al."
    title: "Effects of Scheduled Waiting for Psychotherapy in Patients With Major Depression"
    container: "Journal of Nervous and Mental Disease"
    year: 2017
    detail: "205(8):611-617"
    pmid: "27861459"
    doi: "10.1097/NMD.0000000000000616"
  - authors: "Toffolutti V, Stuckler D, McKee M, et al."
    title: "The employment and mental health impact of integrated Improving Access to Psychological Therapies: Evidence on secondary health care utilization from a pragmatic trial in three English counties"
    container: "Journal of Health Services Research & Policy"
    year: 2021
    detail: "26(4):224-233"
    pmid: "33771070"
    doi: "10.1177/1355819621997493"
  - authors: "Freedland KE, Carney RM, Rich MW, et al."
    title: "Cognitive Behavior Therapy for Depression and Self-Care in Heart Failure Patients: A Randomized Clinical Trial"
    container: "JAMA Internal Medicine"
    year: 2015
    detail: "175(11):1773-82"
    pmid: "26414759"
    doi: "10.1001/jamainternmed.2015.5220"
  - authors: "Sohanpal R, Pinnock H, Steed L, et al."
    title: "A tailored psychological intervention for anxiety and depression management in people with chronic obstructive pulmonary disease: TANDEM RCT and process evaluation"
    container: "Health Technology Assessment"
    year: 2024
    detail: "28(1):1-129"
    pmid: "38229579"
    doi: "10.3310/PAWA7221"
  - authors: "Pettit S, Qureshi A, Lee W, et al."
    title: "Variation in referral and access to new psychological therapy services by age: an empirical quantitative study"
    container: "British Journal of General Practice : the Journal of the Royal College of General Practitioners"
    year: 2017
    detail: "67(660):e453-e459"
    pmid: "28583944"
    doi: "10.3399/bjgp17X691361"
  - authors: "Prina AM, Marioni RE, Hammond GC, et al."
    title: "Improving access to psychological therapies and older people: findings from the Eastern Region"
    container: "Behaviour Research and Therapy"
    year: 2014
    detail: "56(100):75-81"
    pmid: "24727362"
    doi: "10.1016/j.brat.2014.03.008"
  - authors: "Coventry P, Lovell K, Dickens C, et al."
    title: "Integrated primary care for patients with mental and physical multimorbidity: cluster randomised controlled trial of collaborative care for patients with depression comorbid with diabetes or cardiovascular disease"
    container: "BMJ"
    year: 2015
    detail: "350:h638"
    pmid: "25687344"
    doi: "10.1136/bmj.h638"
  - authors: "Camacho EM, Ntais D, Coventry P, et al."
    title: "Long-term cost-effectiveness of collaborative care (vs usual care) for people with depression and comorbid diabetes or cardiovascular disease: a Markov model informed by the COINCIDE randomised controlled trial"
    container: "BMJ Open"
    year: 2016
    detail: "6(10):e012514"
    pmid: "27855101"
    doi: "10.1136/bmjopen-2016-012514"
  - authors: "LePoire E, Whitfield J, Bauer A, et al."
    title: "Real-world implementation of Collaborative Care in the United States: a systematic review"
    container: "BMC Primary Care"
    year: 2026
    detail: "27(1)"
    pmid: "42210094"
    doi: "10.1186/s12875-026-03368-5"
  - authors: "Smith ORF, Clark DM, Hensing G, et al."
    title: "Cost-benefit of IAPT Norway and effects on work-related outcomes and health care utilization: results from a randomized controlled trial using registry-based data"
    container: "Psychological Medicine"
    year: 2025
    detail: "55:e86"
    pmid: "40719346"
    doi: "10.1017/S003329172500025X"
  - authors: "National Institute for Health and Care Excellence"
    title: "Depression in adults with a chronic physical health problem: recognition and management (CG91)"
    container: "NICE"
    year: 2009
    url: "https://www.nice.org.uk/guidance/cg91"
  - authors: "National Institute for Health and Care Excellence"
    title: "Depression in adults: treatment and management (NG222)"
    container: "NICE"
    year: 2022
    url: "https://www.nice.org.uk/guidance/ng222"
  - authors: "National Institute for Health and Care Excellence"
    title: "Dementia: assessment, management and support for people living with dementia and their carers (NG97)"
    container: "NICE"
    year: 2018
    url: "https://www.nice.org.uk/guidance/ng97"
  - authors: "Licht-Strunk E, van der Windt DA, van Marwijk HW, et al."
    title: "The prognosis of depression in older patients in general practice and the community. A systematic review"
    container: "Family practice"
    year: 2007
    detail: "24(2):168-80"
    pmid: "17237495"
    doi: "10.1093/fampra/cml071"
  - authors: "Sami MB, Nilforooshan R"
    title: "The natural course of anxiety disorders in the elderly: a systematic review of longitudinal trials"
    container: "International psychogeriatrics"
    year: 2015
    detail: "27(7):1061-9"
    pmid: "25192470"
    doi: "10.1017/S1041610214001847"
  - authors: "Allida S, Cox KL, Hsieh CF, et al."
    title: "Pharmacological, psychological, and non-invasive brain stimulation interventions for treating depression after stroke"
    container: "The Cochrane database of systematic reviews"
    year: 2020
    detail: "1(1):CD003437"
    pmid: "31989584"
    doi: "10.1002/14651858.CD003437.pub4"
  - authors: "Cuijpers P, Harrer M, Miguel C, et al."
    title: "Five decades of research on psychological treatments of depression: A historical and meta-analytic overview"
    container: "The American psychologist"
    year: 2025
    detail: "80(3):297-310"
    pmid: "37971844"
    doi: "10.1037/amp0001250"
  - authors: "Williams ACC, Fisher E, Hearn L, et al."
    title: "Psychological therapies for the management of chronic pain (excluding headache) in adults"
    container: "The Cochrane database of systematic reviews"
    year: 2020
    detail: "8(8):CD007407"
    pmid: "32794606"
    doi: "10.1002/14651858.CD007407.pub4"
  - authors: "Burke A, Bachmann M, Jones CEL, et al."
    title: "Recovery, completion and further referral after Improving Access to Psychological Therapies in Norfolk and Waveney"
    container: "BJPsych open"
    year: 2025
    detail: "11(4):e140"
    pmid: "40620069"
    doi: "10.1192/bjo.2025.10045"
---

## The standing claim

The best-evidenced lever in this domain is whether psychological care is built into the care of physical illness and later life rather than left to separate services: collaborative care, in which a care manager coordinates psychological treatment and medication with the person's own doctor, improves depression in randomised trials, including a UK trial in people aged 65 and over. Psychological therapy works in later life, and older people do at least as well as younger adults once they reach it. Antidepressants on their own are weaker in the oldest and were no better than placebo in depression with Alzheimer's disease. What treating the mind does not do, on present evidence, is lengthen life or reliably improve physical health: the case rests on how people feel and function. The largest measurable failure is not in treatment but in reaching people: older adults are referred to psychological therapy at a fraction of the rate their need implies.

## What illness and age do to the mind

Depression is common alongside physical illness: about a third of people after a stroke (Hackett and Pickles, 2014), a fifth of people with heart failure, rising to two in five in the most severe (Rutledge et al., 2006), and between a quarter and two fifths of people in hospital cancer and palliative care have a mood disorder (Mitchell et al., 2011). Across 245,404 adults in 60 countries, depression alongside a chronic disease was associated with the worst health of any combination measured (Moussavi et al., 2007), and after a heart attack depression is associated with about double the risk of death within two years (Meijer et al., 2011). These are associations, and the trials below test whether treating the depression removes the excess risk; so far they find it does not.

Left alone, depression in later life tends to last. Across 12 studies of older people in the community and general practice, at two years a third were well, a third still depressed and a fifth had died (Cole et al., 1999). Some depression lifts without treatment, about half within a year in adult primary-care samples, but less often in older adults (Whiteford et al., 2012). General practitioners correctly recognise about half of it (Mitchell et al., 2009). After intensive care, one in five survivors has clinically important post-traumatic stress symptoms a year later, more often after prior mental illness, benzodiazepines and frightening memories of the unit (Parker et al., 2015). These frequencies are graded **moderate**; the causal role of the specific exposures is **low**.

## What the evidence settles

**Collaborative care improves depression, by a small to moderate amount.** A Cochrane review of 79 trials found depression improved in the short and long term (SMD −0.34 and −0.35), though not into the very long term (Archer et al., 2012). In older people, the US IMPACT trial found 45% against 19% had their symptoms halved at 12 months (Unützer et al., 2002), and the UK CASPER trial, 705 people aged 65 or over with subthreshold depression in 32 practices, found a smaller difference, of uncertain clinical importance at four months, with fewer people reaching case-level depression at a year (15.7% against 27.8%) and a cost per QALY of £9,633 (Gilbody et al., 2017; Lewis et al., 2017). Its attrition was higher in the treated arm, which is the main reason the grade stays **moderate**. Collaborative care also improves physical illness burden a little (d = 0.27; van Eck van der Sluijs et al., 2017), but other reviews find little or no physical benefit, so that part is **low**.

**Psychological therapy works in later life.** Across 44 studies, g = 0.64 against control, with smaller effects in better trials and against usual care, and g = 0.27 maintained at six months or more (Cuijpers et al., 2014). In more than 100,000 patients in eight English services, older adults were more likely than working-age adults to recover reliably (OR 1.33) and less likely to drop out (Saunders et al., 2021), an observational comparison with likely selection.

**Antidepressants help in physical illness, and help older people less.** Against placebo in physical illness, response OR 2.33, probably inflated by publication bias (Rayner et al., 2010). In people aged 60 or over the difference is modest (44.4% against 34.7%; Nelson et al., 2008), in trials restricted to people aged 65 or over it was not significant (Tedeschini et al., 2011), and in patient-level data it was robust only where depression was long-standing and moderate to severe (Nelson et al., 2013). In depression with Alzheimer's disease, sertraline and mirtazapine did no better than placebo and caused more adverse reactions (43% and 41% against 26%) (Banerjee et al., 2011). In older people with depression, antidepressants are associated with more falls, low sodium and deaths, though confounding by indication is likely (Coupland et al., 2011).

**Treating the mind does not, so far, lengthen life.** After coronary heart disease, psychological treatment did not reduce total mortality (RR 0.90, 0.77 to 1.05) (Richards et al., 2017), and a 2025 Cochrane update across coronary disease, heart failure and atrial fibrillation found less depression and anxiety but no effect on physical quality of life, mortality or major cardiovascular events (Ski et al., 2025). In type 2 diabetes, psychological treatment lowers HbA1c by about 0.33%, which its authors call minimal clinical benefit (Winkley et al., 2020).

**Some of the clearest benefits are for carers and in mild to moderate dementia.** START, a structured coping programme delivered by supervised psychology graduates to 260 family carers of people with dementia, reduced carers' anxiety and depression at a cost not significantly different from usual care (Livingston et al., 2013; Knapp et al., 2013). In mild to moderate dementia, group cognitive stimulation brings a small gain in cognition (Woods et al., 2023), and individual cognitive rehabilitation substantially helps people reach the everyday goals it targets, at high certainty, though driven largely by one large trial (Kudlicka et al., 2023).

## What people say

Older people with depression who are not in treatment often see it as a normal response to ageing and hard times, prefer to manage milder symptoms themselves while seeing professional help as sometimes necessary for more severe depression, and weigh treatment against trust, familiarity, fear of harm, stigma and ageism (Nair et al., 2020). Family carers of stroke survivors describe a heavy daily and emotional burden and long-term unmet needs after discharge (Zou et al., 2026; Denham et al., 2020). Both are graded **moderate**, and both point the same way: an offer that does not fit how people understand their own distress will not be taken up, whatever its effect size.

## What the NHS asks, and what it measures

NICE's guidance, read at source for this assessment, recommends the model the trials support. CG91 places collaborative care within stepped care for people with a chronic physical health problem and associated functional impairment, and warns that SSRIs may cause or worsen low sodium, especially in older people. NG222 (2022) recommends considering collaborative care particularly for older people, those with significant physical health problems or social isolation. NG97 recommends group cognitive stimulation for mild to moderate dementia, psychological treatments for mild to moderate depression or anxiety in dementia, psychoeducation and skills training for carers, and says antidepressants should not be routinely offered for mild to moderate depression in mild to moderate dementia, which is what HTA-SADD found.

**England measures psychological therapy outcomes better than almost anywhere.** NHS Talking Therapies records symptom scores before and after treatment for 98% of patients and publishes them by service, and across services shorter waits, more sessions and fewer missed appointments go with better outcomes (Clark et al., 2017). That is a service-level association from 2014–15 data, not proof that any one person does better if seen sooner; the only randomised test of a wait found, 33 people in Finland given a scheduled six-month wait, found no harm (Ahola et al., 2017). The service's access and waiting-time standards could not be read at source for this assessment, because NHS England's pages returned nothing, so this page does not state them.

**What is not measured is psychology inside physical-health and older people's services.** No national standard or count of it was found in the sources searched. The nearest evidence is mixed: one stepped-wedge evaluation of integrated Talking Therapies for long-term conditions in three English counties found lower depression scores and lower secondary-care spending over three months (Toffolutti et al., 2021); CBT for depression in heart failure raised remission from 19% to 46% without improving self-care or physical function (Freedland et al., 2015); and a cognitive-behavioural approach delivered by respiratory professionals to 423 people with COPD in 12 NHS trusts was neither clinically effective nor cost-effective (Sohanpal et al., 2024).

## Where practice stands: the referral gap

The gap is at the door. In South West England, referral as a share of estimated need fell from 22.95% at age 20 to 24 to 6.00% at 70 to 74, while attendance at first treatment rose with age (Pettit et al., 2017); in the East of England older adults were 4% of referrals and more likely to recover (Prina et al., 2014). These data are regional and over a decade old, and a 2021 analysis still describes older adults as under-represented in these services (Saunders et al., 2021). The intuition that talking therapies are for younger people is wrong about older people and right about the system.

## What good looks like, chosen on outcomes

We define good by whether the person feels and functions better, and choose exemplars on evidence that a model moves that, not on reputation.

**The exemplar is collaborative care, and it does not need importing.** It is the configuration with the most trial evidence in this domain, and it has been tested inside UK general practice twice. CASPER is the direct evidence for older people. COINCIDE, across 36 practices in North West England, combined low-intensity psychological treatment from Talking Therapies practitioners with practice nurses for people with depression and diabetes or heart disease, mean age 58.5; its depression effect was below the prespecified target (Coventry et al., 2015), and modelled over 24 months it cost an estimated £16,123 per QALY with a 0.54 probability of being cost-effective at £20,000 (Camacho et al., 2016). Promising value for money, not proven.

**Abroad, the models worth watching are the ones that measured outcomes.** In the United States, collaborative care in 21 real-world implementations reported depression response of 30% to 58%, with process measures reported inconsistently (LePoire et al., 2026). Norway built Prompt Mental Health Care on England's model and tested it in a randomised trial: in 738 working-age people with anxiety or depression, those offered the service were more likely to be in regular work without benefits two to six years later, with a benefit-cost ratio whose interval crosses zero (Smith et al., 2025). England's own Talking Therapies remains the international reference for outcome measurement; what it does not yet do is reach older people in proportion to their need.

## Through the lenses

The measure is **use value**: does the person feel more capable, less frightened, more themselves. That is the outcome the trials of psychological care move and the outcome they do not convert into survival, and the domain is better described honestly on those terms than sold on a mind–body promise the evidence does not keep. This is the *illness versus disease* distinction (Kleinman) in clinical form: depression in physical illness is the part of the encounter the record is least able to see, and the part most likely to decide whether treatment is sustained. Cross-domain, it meets acute frailty ([D01](/domain/d01/)) at delirium and post-intensive-care distress, rehabilitation ([D04](/domain/d04/)) at motivation and carer strain, and palliative care ([D03](/domain/d03/)) at existential distress and the mood claims that trial evidence there does not support.

{{< vat-profile "domain" "D02" >}}

## Confidence and limits

Collaborative care is moderate-certainty evidence, with differential attrition in the one older-people trial. The physical-health benefits of psychological care are low certainty and inconsistent. The antidepressant evidence in older people is placebo-controlled and consistent in showing a small effect, which is why it is graded moderate despite being unfavourable. The Talking Therapies waiting finding is service-level. The referral-gap data are regional and from 2008 to 2011. NHS Talking Therapies' access and waiting standards, and any count of psychology in acute and older people's services, could not be read at source.

## What we are watching

Whether NHS Talking Therapies sets and reports standards for older adults and people with long-term conditions; whether referral of older people rises towards their share of need; whether collaborative care is commissioned into physical-illness pathways and evaluated there; whether any trial of psychology embedded in acute or older people's physical-health services is run; and whether prescribing for depression in dementia follows NICE's advice not to offer antidepressants routinely.
