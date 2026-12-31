---
title: "Palliative Care"
domain_code: "D03"
description: "In cancer, palliative care alongside treatment improves quality of life a little and there is no evidence it shortens life; home-based care gets more people home; outside cancer the trials show less hospital use, not better comfort"
assessment:
  version: 3
  assessed: "2026-10-21"
  next_review: "2027-01"
  prior_versions:
    - version: 2
      assessed: "2026-10-18"
      note: "Rewritten on the D03 foundations. Timing is no longer called the primary lever, because the one trial that randomised it found no difference in how people felt; integration is. The benefit to mood is withdrawn, the non-cancer evidence (pooled trials, and the null dementia and frailty trials) is added, advance care planning is graded on the large null trials, and the claim that the NHS is the international exemplar is withdrawn as resting on expert reputation rather than outcome. The realist review is no longer cited"
      url: "/assessments/d03-v2/"
    - version: 1
      assessed: "2026-06-18"
      note: "Re-assessed under the pattern grading criteria v0.3. Timing is the one domain where a trial tests it, so the claim stands at moderate confidence for cancer; the link to place of death is now stated as an inference, the realist review's aspects 'could improve outcomes' rather than being 'components of effective' care, and two characterisations the sources do not support are softened"
      url: "/assessments/d03-v1/"
foundations:
  built: "2026-10-21"
  record: "https://github.com/The-Value-Forge/tvf-pipeline-spike/blob/main/docs/audits/d03-foundations-2026-10.md"
  titles:
    natural_history: "What happens in the last year of life, and where people die"
    setting_harms: "What hospital-centred care near death does, and how sure we are it is the cause"
  reading: "In England, between seven and eight in ten deaths come with needs that palliative care addresses, and the number of such deaths is projected to rise by a quarter to two fifths by 2040, driven by dementia. People die along different paths: those dying of cancer stay largely independent until the last few months, those with organ failure fluctuate, and frail older people are dependent for the whole of their final year. A third or more of older people near the end of life in hospital receive treatment that cannot help them, and observational studies link aggressive care and hospital death to worse last weeks and to more grief and post-traumatic stress in the people left behind, though they cannot separate the place from who ends up there. What specialist palliative care does is settled in direction but modest in size: in cancer it improves quality of life a little, at low certainty because the trials cannot be blinded, with no evidence that it shortens life; outside cancer the pooled trials show fewer hospital and emergency visits but no clear gain in quality of life, and the newest dementia and frailty trials are mostly null on their primary outcome. Home-based palliative care gets more people home, at high certainty. Advance care planning reliably produces documents and plans; large trials find it does not change quality of life, and whether it makes care match wishes is still uncertain. Poorer neighbourhoods see more hospital deaths and less specialist care. England is rated top in the world by experts and is mid-table on where people actually die."
  natural_history:
    - id: D03-natural_history-0
      claim: "In England, between seven and eight in ten people who die have needs that palliative care addresses. In England and Wales the number is projected to rise from about 375,000 a year in 2014 to between 469,000 and 537,000 by 2040, with dementia and cancer the main drivers."
      claim_type: natural_history
      confidence: moderate
      outcome: "Need"
      evidence: "Estimates from all deaths in England 2006–2008 using underlying and contributory causes and hospital use: a minimum of 63%, mid-range 69% to 82% (Murtagh et al., 2013). Applying these proportions to other high-income countries is the authors' extrapolation, not something the data show. Projection from death registrations 2006–2014 and official mortality forecasts: a 25% rise if the 2014 proportions hold, 42% if the 2006–2014 trend continues; dementia deaths from about 59,000 to 219,000 a year (Etkind et al., 2017). Need is inferred from cause of death, not measured in people, and the projection is a model."
      pmids: ["23695827", "28514961"]
    - id: D03-natural_history-1
      claim: "People die along different paths. Those dying of cancer are largely independent until the last three months; those with organ failure fluctuate and decline; frail older people are dependent throughout their final year and most dependent in the last month, eight times more likely to be dependent than people who die suddenly."
      claim_type: natural_history
      confidence: moderate
      outcome: "Daily activities"
      evidence: "4,190 decedents aged 65 or over in four US regions, interviewed in their last year (Lunney et al., 2003). Frail decedents: 2.92 dependencies a year before death, 5.84 in the last month; adjusted odds of dependency against sudden death 8.32 (6.46 to 10.73). One large cohort, from the 1980s; the shape is consistent with clinical observation, but no more recent cohort was read here."
      pmids: ["12746362"]
    - id: D03-natural_history-2
      claim: "Pain affects two thirds of people with advanced, metastatic or terminal cancer, and more than a third of all people with cancer report moderate to severe pain."
      claim_type: natural_history
      confidence: moderate
      outcome: "Pain"
      evidence: "Meta-analysis of 117 studies, 63,533 people: 66.4% in advanced, metastatic or terminal disease, 55.0% during anticancer treatment, 39.3% after curative treatment; moderate to severe pain (score 5 or more) 38.0% (van den Beuken-van Everdingen et al., 2016)."
      pmids: ["27112310"]
    - id: D03-natural_history-3
      claim: "In advanced dementia, just over half of nursing-home residents die within 18 months, and eating problems, fever and pneumonia are the common last events. Breathlessness and pain are frequent."
      claim_type: natural_history
      confidence: low
      outcome: "Death and symptoms"
      evidence: "323 nursing-home residents with advanced dementia in 22 US homes followed for 18 months: 54.8% died; eating problems 85.8%, a febrile episode 52.6%, pneumonia 41.1%; dyspnoea 46.0%, pain 39.1%; six-month mortality after pneumonia 46.7% (Mitchell et al., 2009). One cohort, one country."
      pmids: ["19828530"]
    - id: D03-natural_history-4
      claim: "In England and Wales, deaths moved out of hospital between 2004 and 2014: hospital deaths fell from 57.9% to 48.1%, while home deaths rose from 18.3% to 22.9% and care-home deaths from 16.7% to 21.2%. If the trend holds, the care home becomes the most common place of death by 2040; if care-home capacity does not grow, hospital deaths rise again."
      claim_type: natural_history
      confidence: high
      outcome: "Place of death"
      evidence: "All death registrations 2004–2014, and projections to 2040 from official population forecasts (Bone et al., 2017). The past figures are complete registration data and graded high; the projection is a linear model and is not graded with them."
      pmids: ["29017018"]
    - id: D03-natural_history-5
      claim: "Clinicians' predictions of how long a person has left are frequently wrong, in both directions, and no profession is reliably better at it."
      claim_type: natural_history
      confidence: moderate
      outcome: "Prognosis"
      evidence: "Systematic review of 42 studies in palliative populations: categorical estimates correct in 23% to 78%; open estimates from 86 days too short to 93 days too long; probabilistic estimates did better (c-statistic 0.74 to 0.78); no expert subgroup (White et al., 2016). Heterogeneity prevented pooling."
      pmids: ["27560380"]
    - id: D03-natural_history-6
      claim: "People in poorer neighbourhoods die in hospital more often and receive specialist palliative care less often, with a gradient across every step of deprivation."
      claim_type: natural_history
      confidence: moderate
      outcome: "Place of death and access"
      evidence: "Meta-analysis of 112 medium- to high-quality observational studies in high-income countries: most against least deprived neighbourhoods, hospital rather than home death OR 1.30 (1.23 to 1.38), acute hospital care in the last three months OR 1.16, no specialist palliative care OR 1.13; each quintile of area deprivation, hospital death OR 1.07 and no specialist palliative care OR 1.03 (Davies et al., 2019). Observational, mostly measured by neighbourhood rather than by the person's own income, but large, consistent and graded by dose."
      pmids: ["31013279"]
  setting_harms:
    - id: D03-setting_harms-0
      claim: "A third or more of older people near the end of life in hospital receive treatment that cannot benefit them. Separately, about a third of people dying of cancer receive chemotherapy in their last six weeks."
      claim_type: system_state
      confidence: low
      outcome: "Non-beneficial treatment"
      evidence: "Systematic review of 38 studies: 33% to 38% received non-beneficial treatments; resuscitation attempted in a mean 28% of people with advanced disease (range 11% to 90%); chemotherapy in the last six weeks of life, a separate pooled outcome, 33% (24% to 41%) (Cardona-Morrell et al., 2016). The review is of older adults; definitions and settings vary widely, hence low."
      pmids: ["27353273"]
    - id: D03-setting_harms-1
      claim: "Aggressive treatment and death in intensive care or hospital go with worse final weeks for the patient and with more depression, post-traumatic stress and prolonged grief in the carer left behind."
      claim_type: exposure_harm
      confidence: low
      outcome: "Quality of death, carer bereavement"
      evidence: "One US multisite cohort of people with advanced cancer and their carers. Aggressive care: worse patient quality of life and carer major depression OR 3.37 (1.12 to 10.13) (Wright et al., 2008, 332 dyads). ICU death against home death with hospice: carer post-traumatic stress 21.1% against 4.4%, adjusted OR 5.00; hospital death: prolonged grief 21.6% against 5.2%, adjusted OR 8.83 (Wright et al., 2010, 342 dyads). These two papers, and Prigerson et al. (2015) below, share an enrolment window and are very probably drawn from one cohort, so they count as one line of evidence. Small subgroups and wide intervals, and people who die in hospital differ from those who die at home."
      pmids: ["18840840", "20837950"]
    - id: D03-setting_harms-2
      claim: "Chemotherapy near death in people whose cancer is progressing is not associated with longer survival, and in people who are still fairly well it is linked to a worse final week."
      claim_type: exposure_harm
      confidence: low
      outcome: "Quality of death"
      evidence: "Prospective cohort, 312 people with metastatic cancer progressing after at least one regimen, in six US clinics: chemotherapy not associated with survival; quality of the final week worse with chemotherapy in people with good performance status (ECOG 1), OR 0.35 (0.17 to 0.75), and no difference in those with moderate or poor status (Prigerson et al., 2015)."
      pmids: ["26203912"]
    - id: D03-setting_harms-3
      claim: "For frail people, resuscitation after a cardiac arrest in hospital usually ends in death in hospital: frailty roughly triples the odds of dying before discharge, and fewer frail survivors go home."
      claim_type: natural_history
      confidence: high
      outcome: "Survival after resuscitation"
      evidence: "Meta-analysis of three studies, 1,134 in-hospital cardiac arrests, Clinical Frailty Scale, adjusted for age: in-hospital death adjusted OR 2.93 (2.43 to 3.53), high certainty by GRADE for prognostic factors; frailty also linked to less return of circulation and less discharge home (Mowbray et al., 2021); only three studies, mean age 71. In one later US cohort of 324 people aged 65 or over, in-hospital death after resuscitation was 54% at Clinical Frailty Scale 1 to 3 and 84% at 7 to 9 (Hu et al., 2022)."
      pmids: ["34166743", "34981346"]
    - id: D03-setting_harms-4
      claim: "In advanced dementia, two in five residents undergo a burdensome intervention (hospital transfer, emergency visit, drip or tube feeding) in their last three months, far fewer when the family understands the prognosis."
      claim_type: natural_history
      confidence: moderate
      outcome: "Burdensome intervention"
      evidence: "Same 22-home US cohort: 40.7% had at least one, graded moderate as a frequency in one well-run cohort. Where proxies understood the prognosis and expected complications, adjusted OR 0.12 (0.04 to 0.37) (Mitchell et al., 2009): an association, graded low on its own, because understanding may stand for other differences between families."
      pmids: ["19828530"]
  settled:
    - id: D03-settled-0
      claim: "Palliative care alongside usual care improves quality of life a little, and there is no evidence that it shortens life. The size is small and the certainty low; the quality-of-life result survives restriction to the trials least open to bias, the symptom result does not."
      claim_type: effect
      confidence: low
      outcome: "Quality of life"
      evidence: "43 trials of palliative care interventions, not specialist teams only, 12,731 patients: quality of life SMD 0.46 (0.08 to 0.83) at one to three months, attenuated but still significant in the five low-risk-of-bias trials (SMD 0.20, 0.06 to 0.34); symptom burden no longer significant in those trials; survival HR 0.90 (0.69 to 1.17) (Kavalieratos et al., 2016). Cochrane, early palliative care in advanced cancer, 7 trials, 1,614 people: quality of life SMD 0.27 (0.15 to 0.38), low certainty; symptoms SMD −0.23, low; survival and depression very low (Haun et al., 2017). Hospital-based specialist palliative care, 42 trials: quality of life SMD 0.26, low; symptoms very low (Bajwah et al., 2020). A 2025 meta-analysis of 24 cancer trials of early palliative care: quality of life SMD 0.13 (0.06 to 0.19), depression not significantly reduced (Haroen et al., 2025). Outside cancer, 28 trials, 13,664 patients, mean age 74: no significant gain in quality of life (generic SMD 0.18, −0.24 to 0.61, I² 87%), modestly lower symptom burden (SMD −0.12) and less acute care, below (Quinn et al., 2020, JAMA). Low by the reviews' own GRADE, largely because these trials cannot be blinded."
      pmids: ["27893131", "28603881", "32996586", "40296046", "33048152"]
      vat:
        reaches: person
        person: shown
        person_confidence: low
        cost: unmeasured
        accompanied: unmeasured
        carers: measured
        equity: unstratified
        note: "Patient-reported quality of life improved by a small margin in four pooled analyses, including the low-risk-of-bias trials (SMD 0.20), and was not significantly better outside cancer; symptom burden lost significance in the low-risk-of-bias trials and survival was unchanged (HR 0.90); caregiver outcomes were measured and inconsistent, with no effect on caregiver burden in two hospital trials; lower health-care use is not reported as the person's own days, and the time or contact the care itself takes was not reported."
        falsifier: "Adequately powered trials at low risk of bias finding no difference in patient-reported quality of life, or a pooled survival hazard ratio showing shorter life with palliative care."
    - id: D03-settled-1
      claim: "In advanced cancer, specialist palliative care begun soon after diagnosis, alongside oncology, improves quality of life compared with palliative care only on request or at the oncologist's discretion. A benefit to mood is not established."
      claim_type: effect
      confidence: low
      outcome: "Quality of life"
      evidence: "Metastatic lung cancer, 151 patients: quality of life 98.0 against 91.5 at 12 weeks, depressive symptoms 16% against 38%, less aggressive end-of-life care 33% against 54% (Temel et al., 2010). Lung and gastrointestinal cancer, 350 patients: no difference at the primary 12 weeks, better at 24 weeks, with the benefit in lung cancer only (Temel et al., 2016). Cluster trial in 24 oncology clinics, 461 patients: primary outcome not significant at three months, all but one outcome better at four months (Zimmermann et al., 2014). Against them, the Danish trial of early specialist palliative care, 297 people with metastatic cancer, found no effect on any symptom or problem, only on satisfaction with care (Johnsen et al., 2019). Pooled, depression is not significantly reduced (Haun et al., 2017; Haroen et al., 2025). Direction mostly consistent, primary endpoints missed in three of four trials; cancer only. These trials sit inside the Cochrane pool graded low, and on the same evidence the more cautious grade stands."
      pmids: ["20818875", "28029308", "24559581", "31410598"]
      vat:
        reaches: person
        person: shown
        person_confidence: low
        cost: unmeasured
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "Patient-reported quality of life (FACT-L, FACT-G, QUAL-E) was better with early palliative care in one trial at its primary 12 weeks and in two others only at later secondary time points, while the Danish trial found no effect on any symptom or problem and pooled depression was not reduced; one trial reported less aggressive end-of-life care, but the monthly visits' own burden was not measured; less aggressive end-of-life care is treatment intensity, not the person's time."
        falsifier: "A trial of early integrated palliative care in advanced cancer finding no difference in patient-reported quality of life at its pre-specified primary time point, replicating the Danish result."
    - id: D03-settled-2
      claim: "Home-based palliative care makes dying at home more likely, at high certainty, mostly in people with cancer. Its effect on symptoms is small and on carers' grief nil."
      claim_type: effect
      confidence: high
      outcome: "Death at home"
      evidence: "Cochrane review, 23 studies including 16 trials, 37,561 participants, mostly cancer: death at home OR 2.21 (1.31 to 3.71), number needed to treat 5, from seven trials with 1,222 people and I² 71%; small reductions in symptom burden; no effect on carer grief; cost-effectiveness inconclusive (Gomes et al., 2013). Cochrane, home-based end-of-life care against hospital or hospice: dying at home RR 1.31 (1.12 to 1.52), two trials, 539 people, high certainty; effect on symptoms uncertain (Shepperd et al., 2021). The death-at-home result is high on the review's own GRADE; the symptom and grief results are low."
      pmids: ["23744578", "33721912"]
      vat:
        reaches: process
        person: not_shown
        person_confidence: very_low
        cost: unmeasured
        accompanied: unmeasured
        carers: measured
        equity: unstratified
        note: "Death at home was more likely (OR 2.21; RR 1.31, high certainty), with small reductions in symptom burden at lower certainty and no effect on carer grief; home death is read as process because preference was not recorded per person (the reviews assume most people prefer it), and quality of life was measured (six trials and one before-and-after study in the 2013 review) and the evidence on it was conflicting, so no improvement as the person judges it is shown (graded very low by this publication: conflicting, not pooled)."
        falsifier: "Trials recording each person's preferred place of death finding that home palliative care does not raise the proportion who die where they chose."
    - id: D03-settled-3
      claim: "Outside cancer, palliative care reduces hospital admissions and emergency visits and lowers symptom burden a little, but has not been shown to improve quality of life. Single trials in heart failure and breathlessness are positive; the pooled evidence is not."
      claim_type: effect
      confidence: low
      outcome: "Acute care use, quality of life"
      evidence: "28 trials in chronic non-cancer illness, 13,664 patients, mean age 74, ten in heart failure and four in dementia: hospitalisation 38% against 42%, OR 0.80 (0.65 to 0.99); emergency department use OR 0.82 (0.68 to 1.00); symptom burden SMD −0.12; quality of life not significantly different, generic SMD 0.18 (I² 87%), disease-specific 0.07 (Quinn et al., 2020, JAMA). Single trials: heart failure, 150 patients, KCCQ +9.49 at six months, no change in readmission (Rogers et al., 2017); refractory breathlessness in mixed cancer and non-cancer patients, 105 people, breathlessness mastery +0.58 (Higginson et al., 2014). Low for acute care use (a pooled trial result driven by heart failure); very low for quality of life, which is inconsistent and not shown."
      pmids: ["33048152", "28705314", "25465642"]
      vat:
        reaches: harm
        person: not_shown
        person_confidence: very_low
        cost: reduced
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "Across 28 non-cancer trials hospitalisation (38% against 42%) and emergency visits fell and symptom burden was modestly lower (SMD -0.12), but generic and disease-specific quality of life did not differ significantly; single trials in heart failure (KCCQ, FACIT-Pal) and breathlessness (mastery) were positive."
        falsifier: "A pooled analysis of non-cancer trials finding no reduction in hospital admissions or symptom burden, or a consistent quality-of-life gain that would overturn the not-shown reading."
    - id: D03-settled-4
      claim: "Advance care planning reliably produces documents, named decision-makers and more specialist palliative care. In large trials it does not improve quality of life, symptoms or hospital use. Whether it makes care match what people wanted is uncertain: the trials that measured it are small and mixed, and facilitated conversations look better than leaving people to plan alone."
      claim_type: effect
      confidence: low
      outcome: "Care matching wishes, quality of life"
      evidence: "Null on quality of life and care use: ACTION, 1,117 people with advanced cancer in 23 hospitals in six countries, Respecting Choices conversations, fidelity 86%: no difference in quality of life or symptoms, more specialist palliative care (37% against 27%), and 16% found the conversations distressing (Korfage et al., 2020); frail Dutch people aged 75 or over: advance directives 93% against 34%, no change in activation, quality of life or care use (Overbeek et al., 2018); nurse-led planning in 759 frail or multimorbid US patients: documentation 42% against 4%, emergency and hospital use unchanged (Gabbard et al., 2021); a 2025 meta-analysis of 14 cancer trials: more directives and palliative care, no effect on anxiety, depression or quality of life, concordance inconsistent (Zhang et al., 2025). On care matching wishes: inpatients aged 80 or over, among 56 who died, wishes known and followed 86% against 30% (Detering et al., 2010); facilitated against self-directed planning, bereaved carers reported goal-concordant care 95.8% against 75.5%, with fewer post-traumatic stress symptoms (Crowley et al., 2026); emergency-department video plus conversation, among 94 decedents, higher concordance scores (Volandes et al., 2026); in heart failure, concordance uncertain, very low certainty (Nishikawa et al., 2020). A nursing-home video programme reached 22% of residents and did not change transfers, which tests implementation rather than the video (Mitchell et al., 2020)."
      pmids: ["33186365", "29608789", "33427851", "40378812", "20332506", "41233979", "41998266", "32104908", "32628258"]
      vat:
        reaches: process
        person: not_shown
        person_confidence: low
        cost: unchanged
        accompanied: unmeasured
        carers: measured
        equity: unstratified
        note: "Advance directives, surrogate appointment, documentation and specialist palliative care rose, while quality of life, symptoms, activation and hospital use did not change in the large trials; care matching wishes was higher in small trials, judged by assessors, records or bereaved carers rather than by the person, and bereaved carers had fewer post-traumatic stress symptoms after facilitated planning."
        falsifier: "A large trial finding facilitated advance care planning improves goal-concordant care judged against the person's own recorded wishes, or improves patient-reported quality of life."
  experience:
    - id: D03-experience-0
      claim: "People who are dying, their families and their clinicians agree on what matters most: freedom from pain and other symptoms, preparation for death, a sense of completion, a say in treatment, and being treated as a whole person. Patients weight some things more than their doctors do, such as being mentally aware and not being a burden. Dying at home ranked last of nine."
      claim_type: experience
      confidence: low
      outcome: "What matters"
      evidence: "US national survey, 1999: 340 seriously ill patients, 332 bereaved relatives, 361 doctors and 429 other carers; 26 of 44 attributes rated important by more than 70% of every group (Steinhauser et al., 2000). One survey, one country, now old."
      pmids: ["11074777"]
    - id: D03-experience-1
      claim: "For people dying in hospital and their families, good care means expert care, effective communication and shared decision-making, respect and compassion, trust in the clinicians, an adequate environment for care, family involvement and help with financial affairs. Patients add keeping their sense of self; families add further themes of their own."
      claim_type: experience
      confidence: moderate
      outcome: "Dying in hospital"
      evidence: "Review of eight quantitative studies, 1,141 patients and 3,117 family members (Virdun et al., 2015), and a meta-synthesis of 16 qualitative studies built from patients' and families' own words (Virdun et al., 2016). The quantitative review found financial affairs mattered to families and environment and minimising burden to patients; the qualitative synthesis found environment, family involvement and financial affairs common to both. Same team, so not fully independent."
      pmids: ["25921707", "27932631"]
    - id: D03-experience-2
      claim: "Families of people dying in care homes judge end-of-life care by basic care and spiritual support, recognising and treating symptoms, continuity, respecting the person's wishes, environmental, emotional and psychosocial support, being kept informed, helping the family understand, and a partnership in decisions."
      claim_type: experience
      confidence: moderate
      outcome: "Dying in a care home"
      evidence: "Meta-aggregation of 18 qualitative studies of family carers (Gonella et al., 2019)."
      pmids: ["30969160"]
    - id: D03-experience-3
      claim: "For people dying with dementia, what makes the end meaningful is changing identity, bodily comfort, connection and relationships, recognition of the spiritual self, a sense of contribution and legacy, and being respected as a person, held together by making sense of the whole story."
      claim_type: experience
      confidence: moderate
      outcome: "Meaningful dying"
      evidence: "Qualitative systematic review of 60 studies from 16 countries, best-fit framework synthesis with GRADE-CERQual, refined with people affected by dementia (Gabb et al., 2026). The abstract does not give the confidence level for each theme."
      pmids: ["41734101"]
    - id: D03-experience-4
      claim: "Carers come to advance care planning with their own idea of what it is and inside family relationships that shape it. The authors conclude that professionals need communication skill and time to tailor it; that is their recommendation, not a measured finding."
      claim_type: experience
      confidence: moderate
      outcome: "Advance care planning"
      evidence: "Thematic synthesis of 51 qualitative and mixed-methods studies of informal carers (Silies et al., 2021)."
      pmids: ["33952583"]
    - id: D03-experience-5
      claim: "Very old spouses caring for a dying partner pay for it in their own physical and mental health, and the toll continues into bereavement."
      claim_type: experience
      confidence: low
      outcome: "Carer health"
      evidence: "Mixed-methods review of 10 qualitative and 9 quantitative studies of carers aged 75 or over; a small, medium-quality evidence base (Morgan et al., 2020)."
      pmids: ["32516312"]
    - id: D03-experience-6
      claim: "Patients, relatives and the public back emergency care plans such as ReSPECT. People with a plan, and their relatives, trusted it would be followed; carers of people with a learning disability had less confidence, and care-home staff describe conflict with clinicians who attend in an emergency."
      claim_type: experience
      confidence: low
      outcome: "Trust that wishes will be honoured"
      evidence: "NIHR mixed-methods study in 13 general practices and 13 care homes in England, with national surveys (Slowther et al., 2024); workshops and interviews with people with a learning disability and family carers, from the same research team (Russell et al., 2024). Patient and relative recruitment fell short, and minority ethnic groups were under-represented."
      pmids: ["39487818", "39445122"]
  standards:
    - name: "Health and Care Act 2022, section 21: the commissioning duty for palliative care"
      claim_type: system_state
      body: "UK Parliament"
      year: 2022
      status: "Law since July 2022. Integrated care boards must arrange services 'to such extent as it considers necessary', including palliative care 'as the board considers are appropriate'."
      asks: "That palliative care is named among the services an integrated care board must arrange, with the extent left to each board."
      measured: "Nothing nationally that shows whether provision or funding changed."
      evidence: "Read at source (legislation.gov.uk, as enacted). No evaluation found of what the duty has changed."
      sources: ["https://www.legislation.gov.uk/ukpga/2022/31/section/21/enacted"]
    - name: "End of life care for adults: service delivery (NG142)"
      claim_type: system_state
      body: "NICE"
      year: 2019
      status: "Guideline, published 16 October 2019"
      asks: "Read at source. Services should have systems to identify adults likely to be approaching the end of life, naming the Gold Standards Framework, the Amber Care Bundle and SPICT as example tools (1.1.1); then holistic needs assessment, support for carers, review of current treatment, advance care planning, care coordination in primary care and in hospital, smooth transfer between settings, out-of-hours care, and access to highly skilled practitioners when needed (1.9.1)."
      measured: "No national measure of these was found."
      evidence: "No outcome evaluation of the guideline found on PubMed."
      sources: ["https://www.nice.org.uk/guidance/ng142"]
    - name: "Care of dying adults in the last days of life (NG31)"
      claim_type: system_state
      body: "NICE"
      year: 2015
      status: "Guideline, published 16 December 2015"
      asks: "Read at source. Clinical care when a person is judged to be within 2 to 3 days of death: recognising that a person may be dying and documenting why, communication, shared decision-making, maintaining hydration, reviewing and stopping medicines that no longer help, and individualised anticipatory prescribing for agitation, anxiety, breathlessness, nausea, secretions and pain (1.6). Its context section records that the Liverpool Care Pathway was widely adopted until 2014."
      measured: "The National Audit of Care at the End of Life measures hospital practice against it; its reports were not readable here (below)."
      evidence: "No outcome evaluation found on PubMed."
      sources: ["https://www.nice.org.uk/guidance/ng31"]
    - name: "Ambitions for Palliative and End of Life Care, 2021–2026"
      claim_type: system_state
      body: "National Palliative and End of Life Care Partnership"
      year: 2021
      status: "National framework for local action; not mandatory; covers 2021 to 2026. What succeeds it was not verified at source."
      asks: "Not read at source: england.nhs.uk returned an empty page to this session."
      measured: "No national measure tied to it was found."
      evidence: "No evaluation found."
      sources: ["https://www.england.nhs.uk/eolc/ambitions/"]
    - name: "ReSPECT emergency care and treatment plan"
      claim_type: system_state
      body: "Resuscitation Council UK"
      year: 2016
      status: "Recommended process, adopted area by area"
      asks: "A conversation, recorded on one form, about what treatment a person would and would not want in a future emergency, including but not only resuscitation."
      measured: "Not nationally. In one large hospital trust, a plan was made in 4.2% of admissions in January 2019 rising to 6.9% in August 2021, a median of 41 days before death. In 141 general-practice plans, from one research programme reported twice, the person's own preferences were recorded in 57%. In one regional ambulance service in 2024, 377 of 1,827 people with a do-not-resuscitate decision (20%) had some resuscitation attempt, counting bystander CPR given on a call handler's instructions; call handlers initiated 87% of the attempts and 36% of patients had on-scene interventions. Attempts were less likely where an end-of-life single point of access existed (adjusted OR 0.32)."
      evidence: "No outcome trial. Its purpose, care that matches what the person wanted, is untested; the studies measure completion (Anik et al., 2024; Huxley et al., 2024; Whidborne et al., 2026)."
      pmids: ["38458416", "39364226", "42273538"]
    - name: "Palliative care registers in general practice and the Gold Standards Framework"
      claim_type: system_state
      body: "Gold Standards Framework; NHS primary care"
      year: 2004
      status: "Practice registers of people thought to be in their last year of life"
      asks: "Identify, assess and plan care for people approaching the end of life, through a register, team meetings and coordination."
      measured: "Not nationally in a published form found here. Among 5,804 people who died with dementia in one London linked dataset, a third (33.6%) had been identified as having palliative care needs, and a fifth (19.7%) before their last 90 days; earlier identification went with fewer repeated emergency admissions (RR 0.70)."
      evidence: "The framework's only evaluation read here is a small 2007 comparative survey of 12 participating, 12 matched and 18 other practices, in which participating practices reported more standards met (Thomas and Noble, 2007). The dementia finding, from North West London, measures identification of palliative care needs in the record, not a register as such, and is observational (Leniz et al., 2021)."
      pmids: ["17169960", "34053356"]
    - name: "Electronic Palliative Care Coordination Systems (EPaCCS)"
      claim_type: system_state
      body: "NHS England"
      year: 2012
      status: "Shared electronic records of end-of-life preferences, implemented locally"
      asks: "Record and share a person's preferences and plans so that every service can see them."
      measured: "In 20 general practices in one area of England, 18% of 1,723 people who died had a record, and people dying of a non-cancer cause were less likely to (OR 0.41). Those with a record were five times as likely to die in the community (OR 5.10), which is a cross-sectional association, not an effect."
      evidence: "No trial. The cross-sectional study is Pocock et al. (2021). PREPARE is a retrospective observational cohort, using a natural experiment to compare place of death and hospital use with and without a record; its protocol was published in 2025 and no results were found."
      pmids: ["33837112", "40044196"]
    - name: "The Liverpool Care Pathway"
      claim_type: system_state
      body: "Developed in Liverpool, adopted across the NHS"
      year: 2003
      status: "Phased out after an independent review chaired by Baroness Neuberger, published by the Department of Health on 15 July 2013, which recommended replacing it with an individual end-of-life care plan and ending incentive payments for its use (read at source)"
      asks: "A pathway for the last days of life, intended to bring hospice practice into hospitals."
      measured: "No controlled test of it in England was found before or during its national spread."
      evidence: "The review's concerns, as summarised by NICE, were that dying was diagnosed without experienced review, that people were oversedated, and that hydration and medicines were withheld, often through poor implementation rather than the pathway itself. The one cluster-randomised trial read here, of an Italian adaptation in cancer patients, in 16 Italian hospital wards, found no difference in families' rating of overall quality of care (70.5 against 63.0 of 100; difference 7.6, −3.6 to 18.7) (Costantini et al., 2013). The lesson for every standard on this page is that national adoption is not evidence of benefit."
      pmids: ["24139708"]
      sources: ["https://www.gov.uk/government/publications/review-of-liverpool-care-pathway-for-dying-patients", "https://www.nice.org.uk/guidance/ng31/chapter/Context"]
    - name: "National Audit of Care at the End of Life (NACEL)"
      claim_type: system_state
      body: "NHS Benchmarking Network, commissioned for NHS England"
      year: 2018
      status: "National audit of hospital deaths, with a bereaved-carer survey"
      asks: "Not applicable; an audit of practice."
      measured: "Its findings could not be read: its website did not resolve from this session and PubMed holds no record of its reports."
      evidence: "An audit measures what is done, not whether it helps."
      sources: ["https://www.nacel.org.uk/"]
  abroad:
    - id: D03-abroad-0
      country: "Ontario, Canada"
      claim_type: effect
      model: "Community specialist palliative care teams of palliative physicians, nurses and family doctors, available around the clock in people's homes"
      finding: "Among 3,109 people cared for by 11 such teams in 2009 to 2011, about 80% with cancer, matched by propensity score to 3,109 who were not, the risk of dying in hospital was halved (16.2% against 28.6%; RR 0.46, 0.40 to 0.52), with fewer hospital stays and emergency visits in the last two weeks. In a separate population study of non-cancer deaths, newly started physician-delivered palliative care of any kind went with fewer emergency visits and admissions and more deaths at home or in a nursing home rather than hospital overall, but for people dying of dementia it went with more emergency visits, the association differing by where they lived."
      confidence: low
      pmids: ["24906901", "32631907"]
      vat:
        reaches: process
        person: unmeasured
        cost: reduced
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "In matched observational data, dying in hospital fell (RR 0.46) with fewer hospital stays and emergency visits in the last two weeks, and in non-cancer deaths palliative care went with fewer admissions and more deaths at home or in a nursing home, reversed for dementia; preferred place of death was not recorded and no person-judged outcome was measured, so the shift in place of death is read as process."
        falsifier: "A controlled evaluation of the Ontario team model finding no fall in hospital death or late-life hospital use, or deaths at home that the people concerned had not wanted."
    - id: D03-abroad-1
      country: "The Netherlands, the United States and England"
      claim_type: system_state
      model: "Comparison of seven countries' registry and administrative data for people over 65 dying with cancer in 2010; the figures are now sixteen years old"
      finding: "England had 41.7% of these deaths in acute hospitals against 29.4% in the Netherlands and 22.2% in the United States, while spending the least on hospital care in the last six months of life (US$9,342 per person). The United States achieves its low hospital-death figure with intensive care admission in 40.3% of decedents, more than twice any other country, so a low hospital-death rate is not by itself a sign of good care."
      confidence: moderate
      pmids: ["26784775"]
    - id: D03-abroad-2
      country: "Australia"
      claim_type: effect
      model: "The Palliative Care Outcomes Collaboration: every participating service records patient-reported symptoms and problem severity at the point of care, receives structured feedback and is benchmarked nationally"
      finding: "In 30 services and 19,747 patients, 85% with cancer, over three years, outcomes improved in every domain except pain (symptom control, family care, psychological and spiritual care), and became more consistent between services. Uncontrolled before-and-after data."
      confidence: very_low
      pmids: ["25063272"]
      vat:
        reaches: harm
        person: unmeasured
        cost: unmeasured
        accompanied: unmeasured
        carers: measured
        equity: unstratified
        note: "Uncontrolled before-and-after national data showed point-of-care symptom and problem-severity scores improving in every domain except pain, including family care, and becoming more consistent between services."
        falsifier: "A controlled comparison finding services that adopt routine outcome collection and benchmarking do no better on symptom and problem scores than those that do not."
    - id: D03-abroad-3
      country: "Expert rankings of countries"
      claim_type: system_state
      model: "Country experts' ratings of 13 end-of-life care indicators, weighted by carers' preferences, across 81 countries"
      finding: "The United Kingdom received an A with Ireland, Taiwan, Australia, Korea and Costa Rica. This is expert assessment of the system, not a measured patient outcome, and it sits alongside England's mid-table place-of-death figure above."
      confidence: low
      pmids: ["34952169"]
  first_principles:
    - belief: "Most people want to die at home, so dying at home is the mark of good end-of-life care."
      parts:
        - claim: "Most people say they would prefer to die at home."
          claim_type: experience
          confidence: moderate
          evidence: "210 studies, over 100,000 people: most prefer a home death in 75% of studies; among high-quality studies, 31% to 87% of patients (Gomes et al., 2013). Umbrella review of 15 reviews: home the most preferred place of death, 51% to 55% of patients in two meta-analyses (Pinto et al., 2024)."
          pmids: ["23414145", "38237790"]
        - claim: "The preference stays the same as death approaches."
          claim_type: natural_history
          confidence: low
          evidence: "Around four fifths of patients did not change their preferred place as illness progressed, untested statistically (Gomes et al., 2013). In a prospective study of 190 people with advanced cancer, 6.3% changed their preferred place, but the preference depended on the scenario put to them: home with home visits, hospital or palliative care unit with severe symptoms (Valentino et al., 2023). A 2025 review of end-of-life goals and preferences in general, not place specifically, found at least half changed in 10 of 25 studies (Murali et al., 2025), which is indirect here."
          pmids: ["23414145", "37402541", "41236741"]
        - claim: "Home palliative care gets more people home."
          claim_type: effect
          confidence: moderate
          evidence: "Death at home OR 2.21 (Gomes et al., 2013); RR 1.31, high certainty (Shepperd et al., 2021). Both Cochrane."
          pmids: ["23744578", "33721912"]
          vat:
            reaches: process
            person: not_shown
            person_confidence: very_low
            cost: unmeasured
            accompanied: unmeasured
            carers: measured
            equity: unstratified
            note: "Death at home was more likely in two Cochrane reviews (OR 2.21; RR 1.31, high certainty), read as process because preference was not recorded per person; carer grief did not change, and smaller symptom reductions rest on narrative synthesis; quality of life was measured in six trials and one before-and-after study, with conflicting results (graded very low by this publication: conflicting, not pooled)."
            falsifier: "Trials finding home palliative care does not raise the proportion of people who die at home, or at the place each person said they preferred."
        - claim: "A home death is a better death."
          claim_type: exposure_harm
          confidence: very_low
          evidence: "Home death with hospice, not home death in general, went with better final weeks and less carer post-traumatic stress and grief than ICU or hospital death, in one US cohort that cannot separate place from who ends up there (Wright et al., 2010). In a national US survey, dying at home ranked last of nine attributes and freedom from pain first (Steinhauser et al., 2000)."
          pmids: ["20837950", "11074777"]
      verdict: "The preference is real for a majority but not for everyone, and it is conditional: people who would choose home in general often choose hospital if their symptoms are severe. Home palliative care does get more people home. But home death is a proxy, and a weak one: the people asked rank pain relief, preparation and being treated as a person above where they die. The measure that respects them is whether care matched what they wanted when last asked, which no national measure records."
    - belief: "Palliative care means giving up, and it shortens life."
      parts:
        - claim: "Palliative care shortens life."
          claim_type: effect
          confidence: low
          evidence: "No association with survival across 43 trials (HR 0.90, 0.69 to 1.17; Kavalieratos et al., 2016); in early palliative care, HR 0.85 (0.56 to 1.28), very low certainty (Haun et al., 2017)."
          pmids: ["27893131", "28603881"]
          vat:
            reaches: person
            person: shown
            person_confidence: low
            cost: unmeasured
            accompanied: unmeasured
            carers: measured
            equity: unstratified
            note: "Survival did not differ in pooled trials (HR 0.90, 0.69 to 1.17; HR 0.85, 0.56 to 1.28, very low certainty); the same reviews found small gains in self-reported quality of life (SMD 0.20 in the low-risk-of-bias trials; SMD 0.27, low certainty), inconsistent caregiver outcomes, and lower health-care use not reported as the person's own days."
            falsifier: "A pooled survival analysis of palliative care trials with a hazard ratio and interval showing shorter survival with palliative care."
        - claim: "Palliative care lengthens life."
          claim_type: effect
          confidence: very_low
          evidence: "Some single trials found longer survival: median 11.6 against 8.9 months in metastatic lung cancer (Temel et al., 2010); one-year survival 63% against 48% when started early rather than three months later, which compares timing, not palliative care against none (Bakitas et al., 2015). Pooled, the effect is not shown."
          pmids: ["20818875", "25800768"]
          vat:
            reaches: person
            person: shown
            person_confidence: very_low
            cost: unchanged
            accompanied: unmeasured
            carers: unmeasured
            equity: unstratified
            note: "Survival was longer in two single trials (median 11.6 against 8.9 months; one-year 63% against 48% comparing early with delayed start), at very low confidence and not shown when pooled; quality of life was better against standard care in the lung cancer trial and did not differ in the timing trial, which compares timing rather than palliative care against none; hospital days, intensive care days and emergency visits were similar in the timing trial."
            falsifier: "Further trials or a pooled analysis finding no survival difference, as the existing pooled estimates already suggest."
      verdict: "There is no evidence that palliative care shortens life, which is the fear. The opposite claim, that it lengthens life, is sometimes made on the strength of single trials and is not established either. What it reliably does is make the time a little better."
    - belief: "Talking about dying takes away hope and harms patients."
      parts:
        - claim: "End-of-life conversations cause depression or worry."
          claim_type: exposure_harm
          confidence: low
          evidence: "In a US cohort of 332 people with advanced cancer, those who had discussed the end of life with their doctor had no more major depression (8.3% against 5.8%, adjusted OR 1.33, 0.54 to 3.32, an interval too wide to rule out a tripling) and no more worry, and had less ventilation, resuscitation and intensive care near death (Wright et al., 2008). In the ACTION trial, 16% found planning conversations distressing, with no loss of quality of life (Korfage et al., 2020). One unexplained signal stands against this: the Cochrane review of advance care planning in heart failure noted higher all-cause mortality in the planning arms (RR 1.32, 1.04 to 1.67, five studies), which the review reports without a certainty rating or a mechanism (Nishikawa et al., 2020)."
          pmids: ["18840840", "33186365", "32104908"]
        - claim: "Facilitated planning conversations help the people left behind."
          claim_type: effect
          confidence: low
          evidence: "Relatives of those who died after facilitated advance care planning had less stress, anxiety and depression (Detering et al., 2010), in one single-centre trial; bereaved carers had fewer post-traumatic stress symptoms after facilitated rather than self-directed planning, with no difference in depression or anxiety (Crowley et al., 2026)."
          pmids: ["20332506", "41233979"]
          vat:
            reaches: process
            person: unmeasured
            cost: unmeasured
            accompanied: unmeasured
            carers: measured
            equity: unstratified
            note: "Bereaved relatives had less stress, anxiety and depression after facilitated planning in one single-centre trial, and fewer post-traumatic stress symptoms but no difference in depression or anxiety against self-directed planning in another; these are carers' outcomes, kept apart from the person's ladder; for the patients, wishes were more often known and followed, judged from records, and carers reported more goal-concordant care, both read as process, with satisfaction the only patient-reported outcome."
            falsifier: "A multi-centre trial finding no difference in bereaved carers' post-traumatic stress, anxiety or depression after facilitated against usual or self-directed planning."
      verdict: "The evidence finds no harm to mood or quality of life from talking about dying, though a minority find the conversations distressing, and some benefit to families; one heart-failure mortality signal is unexplained and should be watched rather than dismissed. The studies are few and imprecise, so the honest statement is that the fear is not supported, not that the benefit is proven."
    - belief: "Earlier palliative care is better."
      parts:
        - claim: "Starting palliative care early in advanced cancer beats waiting for a crisis or a request."
          claim_type: effect
          confidence: low
          evidence: "Temel et al. (2010) and, with missed primary endpoints but the same direction, Temel et al. (2016) and Zimmermann et al. (2014); against them, the null Danish trial (Johnsen et al., 2019)."
          pmids: ["20818875", "28029308", "24559581", "31410598"]
          vat:
            reaches: person
            person: shown
            person_confidence: low
            cost: unmeasured
            accompanied: unmeasured
            carers: unmeasured
            equity: unstratified
            note: "Patient-reported quality of life was better with early palliative care at the primary endpoint in one trial and at later secondary time points in two that missed their primary endpoint, while the Danish trial found no effect on symptoms or problems, only on satisfaction."
            falsifier: "A trial of early integrated palliative care in advanced cancer finding no difference in patient-reported quality of life at its pre-specified primary time point."
        - claim: "Starting it now beats starting it three months from now."
          claim_type: effect
          confidence: low
          evidence: "The one trial that randomised timing, 207 people with advanced cancer, found no difference in quality of life, symptoms, mood or use of hospital care; one-year survival was 63% against 48% (Bakitas et al., 2015)."
          pmids: ["25800768"]
          vat:
            reaches: none
            person: not_shown
            person_confidence: low
            cost: unchanged
            accompanied: unmeasured
            carers: unmeasured
            equity: unstratified
            note: "In the one timing trial quality of life, symptom impact, mood and hospital, intensive care and emergency use did not differ; one-year survival was higher (63% against 48%), a single-trial result not counted at this claim's confidence."
            falsifier: "A trial randomising timing finding better patient-reported quality of life or symptoms with immediate start, or replicating the survival difference."
      verdict: "As in acute frailty, two claims share one slogan. Integrating palliative care from diagnosis, rather than leaving it to the end or to a request, is mostly supported in cancer trials, at low certainty because they cannot be blinded and one of four is null. Moving the same care a few months earlier has been tested once and did not change how people felt. The lever is getting it in at all, not shaving weeks off the start."
    - belief: "Palliative care saves money."
      parts:
        - claim: "A palliative care consultation early in a hospital stay lowers that stay's cost."
          claim_type: effect
          confidence: low
          evidence: "Six cohort samples, 133,118 patients, of whom 3.6% received a consultation: consultation within three days of admission went with lower direct hospital costs (−US$3,237, −3,581 to −2,893), more for cancer and for more comorbidity (May et al., 2018). Observational, with instrumental variables where available. In a pragmatic trial in 11 US hospitals, 24,065 patients aged 65 or over with COPD, dementia or kidney failure, consulting by default raised consultations from 17% to 44% but did not shorten the stay (median −0.53%, −3.51% to 2.53%), while increasing do-not-resuscitate orders and discharge to hospice (Courtright et al., 2024)."
          pmids: ["29710177", "38227032"]
          vat:
            reaches: process
            person: unmeasured
            cost: unchanged
            accompanied: unmeasured
            carers: unmeasured
            equity: unstratified
            note: "Direct hospital costs were lower with consultation within three days in observational cohorts, while in the pragmatic trial default consultation did not shorten the stay but raised do-not-resuscitate orders and discharge to hospice."
            falsifier: "A randomised trial of early consultation finding no reduction in direct hospital costs per stay."
        - claim: "Palliative care services are cost-effective."
          claim_type: effect
          confidence: very_low
          evidence: "Trial-based evidence is inconclusive for home palliative care (Gomes et al., 2013) and inconsistent for hospital-based specialist palliative care (Bajwah et al., 2020)."
          pmids: ["23744578", "32996586"]
          vat:
            reaches: person
            person: shown
            person_confidence: low
            cost: unmeasured
            accompanied: unmeasured
            carers: measured
            equity: unstratified
            note: "Cost-effectiveness evidence was inconclusive for home palliative care (six studies) and inconsistent for hospital-based specialist palliative care (four full economic studies); the same reviews found small gains in self-reported quality of life with hospital-based care (SMD 0.26, low), more home deaths and small symptom reductions with home care, and no effect on carer grief or caregiver burden."
            falsifier: "Full economic evaluations alongside trials finding palliative care services cost more per unit of benefit than accepted thresholds."
      verdict: "A hospital stay that includes an early palliative consultation tends to cost less in observational data, but when a trial put consultations in by default the stay did not get shorter. Whether palliative care services as a whole are cost-effective is not settled by the trials. The case for it rests on what it does for people, which is better evidenced than what it saves."
  open:
    - id: D03-open-0
      question: "Does advance care planning lead to care that matches what people wanted?"
      claim_type: effect
      confidence: low
      evidence: "Fourteen of 39 reviews found more goal-concordant care (Crooks et al., 2025). In nursing homes, quality-of-care outcomes are mixed and only a minority of hospital-use outcomes positive (Burks et al., 2023). A meta-analysis of 13 studies, randomised and observational, links discussion-based planning, not documentation, with home death, with considerable heterogeneity (Kim et al., 2026). The largest trials are null on quality of life (Korfage et al., 2020; Overbeek et al., 2018). Preferences often change (Murali et al., 2025), which makes 'concordant with the plan' a moving target."
      pmids: ["40537886", "39491923", "42867273", "41236741", "33186365", "29608789"]
      vat:
        reaches: process
        person: not_shown
        person_confidence: low
        cost: unchanged
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "Reviews find documentation and, in 14 of 39 reviews, goal-concordant care increased, with mixed quality-of-care and mostly negative hospital-use outcomes in nursing homes; the two largest trials found no change in quality of life, and the home-death association is observational and heterogeneous."
        falsifier: "Randomised trials measuring concordance against preferences the person stated, re-elicited as they change, finding no difference between advance care planning and usual care."
    - id: D03-open-1
      question: "Does palliative care help people dying with dementia or frailty, as it helps in cancer?"
      claim_type: effect
      confidence: low
      evidence: "The trials now exist and are mostly null on their primary outcome. IN-PEACE, 201 community-dwelling people with moderate to severe dementia: no change in neuropsychiatric symptoms over 24 months, but emergency visits and admissions fell (RR 0.45, 0.31 to 0.65) (Sachs et al., 2025). KOPAL, specialist palliative case conferences for heart failure, COPD and dementia in 49 German practices: no change in admissions or quality of life (Mallon et al., 2024). PACE, a palliative care programme in 78 nursing homes in seven countries: no improvement in comfort in the last week of life, with or without dementia (Miranda et al., 2021). IMPETUS-D, staff training in 24 Australian nursing homes: no fall in hospital transfers, with poor uptake (Tropea et al., 2022). Frailty+, short-term specialist palliative home care for people aged 70 or over with frailty in Belgium: no symptom effect, most patients had one visit (de Nooijer et al., 2025). Default consultation for older inpatients with dementia, COPD or kidney failure: more hospice discharge, same length of stay (Courtright et al., 2024). In Ontario's population data, palliative care for people dying of dementia went with more emergency visits (Quinn et al., 2020, BMJ). Across these, fewer hospital episodes is the most consistent signal; better symptoms or comfort is not shown, and several trials failed to deliver the intervention."
      pmids: ["39878993", "38783755", "33678179", "35164695", "39900422", "38227032", "32631907"]
      vat:
        reaches: process
        person: not_shown
        person_confidence: low
        cost: unchanged
        accompanied: unmeasured
        carers: measured
        equity: stratified
        note: "Primary outcomes were null across the trials (neuropsychiatric symptoms, comfort in the last week of life, symptoms in frailty, quality of life and admissions in KOPAL, hospital transfers); emergency visits and admissions fell in IN-PEACE and hospice discharge rose with default consultation, but hospital use did not fall consistently and rose with palliative care in dementia in Ontario's data; IN-PEACE also measured caregiver depression and distress, and the trials were confined to people with dementia or frailty."
        falsifier: "A well-delivered trial in dementia or frailty finding improved comfort, symptoms or quality of life, or a replicated reduction in hospital episodes across settings."
    - id: D03-open-2
      question: "Is place of death the right measure of a good death?"
      claim_type: experience
      confidence: low
      evidence: "People rank it below pain relief and preparation (Steinhauser et al., 2000); congruence between preferred and actual place ranges from 21% to 100%, worse outside cancer (Pinto et al., 2024); documenting a preference did not change where people died in one home-care cohort, where 82.5% died at home in any case, leaving little room for a difference (Reguillo et al., 2026)."
      pmids: ["11074777", "38237790", "42072943"]
    - id: D03-open-3
      question: "What closes the deprivation gap in where and how poorer people die?"
      claim_type: effect
      confidence: very_low
      evidence: "The gradient is well described (Davies et al., 2019). No intervention tested against it was found in this search."
      pmids: ["31013279"]
      vat:
        reaches: none
        person: unmeasured
        cost: unmeasured
        accompanied: unmeasured
        carers: unmeasured
        equity: stratified
        note: "The cited review is observational and reports the deprivation gradient in hospital death and specialist palliative care (OR 1.30 and 1.13, most against least deprived); no intervention was tested against it."
        falsifier: "A tested intervention that narrows the deprivation gap in hospital death or in receipt of specialist palliative care."
sources:
  - authors: "Temel JS, Greer JA, Muzikansky A, et al."
    title: "Early palliative care for patients with metastatic non-small-cell lung cancer"
    container: "New England Journal of Medicine"
    year: 2010
    detail: "363(8):733-42"
    pmid: "20818875"
    doi: "10.1056/NEJMoa1000678"
  - authors: "Quinn KL, Shurrab M, Gitau K, et al."
    title: "Association of Receipt of Palliative Care Interventions With Health Care Use, Quality of Life, and Symptom Burden Among Adults With Chronic Noncancer Illness: A Systematic Review and Meta-analysis"
    container: "JAMA"
    year: 2020
    detail: "324(14):1439-1450"
    pmid: "33048152"
    doi: "10.1001/jama.2020.14205"
  - authors: "Murtagh FE, Bausewein C, Verne J, et al."
    title: "How many people need palliative care? A study developing and comparing methods for population-based estimates"
    container: "Palliative Medicine"
    year: 2013
    detail: "28(1):49-58"
    pmid: "23695827"
    doi: "10.1177/0269216313489367"
  - authors: "Etkind SN, Bone AE, Gomes B, et al."
    title: "How many people will need palliative care in 2040? Past trends, future projections and implications for services"
    container: "BMC Medicine"
    year: 2017
    detail: "15(1):102"
    pmid: "28514961"
    doi: "10.1186/s12916-017-0860-2"
  - authors: "Lunney JR, Lynn J, Foley DJ, et al."
    title: "Patterns of functional decline at the end of life"
    container: "JAMA"
    year: 2003
    detail: "289(18):2387-92"
    pmid: "12746362"
    doi: "10.1001/jama.289.18.2387"
  - authors: "Bone AE, Gomes B, Etkind SN, et al."
    title: "What is the impact of population ageing on the future provision of end-of-life care? Population-based projections of place of death"
    container: "Palliative Medicine"
    year: 2017
    detail: "32(2):329-336"
    pmid: "29017018"
    doi: "10.1177/0269216317734435"
  - authors: "Davies JM, Sleeman KE, Leniz J, et al."
    title: "Socioeconomic position and use of healthcare in the last year of life: A systematic review and meta-analysis"
    container: "PLoS Medicine"
    year: 2019
    detail: "16(4):e1002782"
    pmid: "31013279"
    doi: "10.1371/journal.pmed.1002782"
  - authors: "Cardona-Morrell M, Kim J, Turner RM, et al."
    title: "Non-beneficial treatments in hospital at the end of life: a systematic review on extent of the problem"
    container: "International Journal for Quality in Health Care : Journal of the International Society for Quality in Health Care"
    year: 2016
    detail: "28(4):456-69"
    pmid: "27353273"
    doi: "10.1093/intqhc/mzw060"
  - authors: "Wright AA, Zhang B, Ray A, et al."
    title: "Associations between end-of-life discussions, patient mental health, medical care near death, and caregiver bereavement adjustment"
    container: "JAMA"
    year: 2008
    detail: "300(14):1665-73"
    pmid: "18840840"
    doi: "10.1001/jama.300.14.1665"
  - authors: "Wright AA, Keating NL, Balboni TA, et al."
    title: "Place of death: correlations with quality of life of patients with cancer and predictors of bereaved caregivers' mental health"
    container: "Journal of Clinical Oncology : Official Journal of the American Society of Clinical Oncology"
    year: 2010
    detail: "28(29):4457-64"
    pmid: "20837950"
    doi: "10.1200/JCO.2009.26.3863"
  - authors: "Mowbray FI, Manlongat D, Correia RH, et al."
    title: "Prognostic association of frailty with post-arrest outcomes following cardiac arrest: A systematic review and meta-analysis"
    container: "Resuscitation"
    year: 2021
    detail: "167:242-250"
    pmid: "34166743"
    doi: "10.1016/j.resuscitation.2021.06.009"
  - authors: "Hu FY, Streiter S, O'Mara L, et al."
    title: "Frailty and Survival After In-Hospital Cardiopulmonary Resuscitation"
    container: "Journal of General Internal Medicine"
    year: 2022
    detail: "37(14):3554-3561"
    pmid: "34981346"
    doi: "10.1007/s11606-021-07199-1"
  - authors: "Kavalieratos D, Corbelli J, Zhang D, et al."
    title: "Association Between Palliative Care and Patient and Caregiver Outcomes: A Systematic Review and Meta-analysis"
    container: "JAMA"
    year: 2016
    detail: "316(20):2104-2114"
    pmid: "27893131"
    doi: "10.1001/jama.2016.16840"
  - authors: "Haun MW, Estel S, Rücker G, et al."
    title: "Early palliative care for adults with advanced cancer"
    container: "Cochrane Database of Systematic Reviews"
    year: 2017
    detail: "6(6):CD011129"
    pmid: "28603881"
    doi: "10.1002/14651858.CD011129.pub2"
  - authors: "Johnsen AT, Petersen MA, Sjøgren P, et al."
    title: "Exploratory analyses of the Danish Palliative Care Trial (DanPaCT): a randomized trial of early specialized palliative care plus standard care versus standard care in advanced cancer patients"
    container: "Supportive Care in Cancer : Official Journal of the Multinational Association of Supportive Care in Cancer"
    year: 2019
    detail: "28(5):2145-2155"
    pmid: "31410598"
    doi: "10.1007/s00520-019-05021-7"
  - authors: "Gomes B, Calanzani N, Curiale V, et al."
    title: "Effectiveness and cost-effectiveness of home palliative care services for adults with advanced illness and their caregivers"
    container: "Cochrane Database of Systematic Reviews"
    year: 2013
    detail: "2013(6):CD007760"
    pmid: "23744578"
    doi: "10.1002/14651858.CD007760.pub2"
  - authors: "Shepperd S, Gonçalves-Bradley DC, Straus SE, et al."
    title: "Hospital at home: home-based end-of-life care"
    container: "Cochrane Database of Systematic Reviews"
    year: 2021
    detail: "3(3):CD009231"
    pmid: "33721912"
    doi: "10.1002/14651858.CD009231.pub3"
  - authors: "Korfage IJ, Carreras G, Arnfeldt Christensen CM, et al."
    title: "Advance care planning in patients with advanced cancer: A 6-country, cluster-randomised clinical trial"
    container: "PLoS Medicine"
    year: 2020
    detail: "17(11):e1003422"
    pmid: "33186365"
    doi: "10.1371/journal.pmed.1003422"
  - authors: "Overbeek A, Korfage IJ, Jabbarian LJ, et al."
    title: "Advance Care Planning in Frail Older Adults: A Cluster Randomized Controlled Trial"
    container: "Journal of the American Geriatrics Society"
    year: 2018
    detail: "66(6):1089-1095"
    pmid: "29608789"
    doi: "10.1111/jgs.15333"
  - authors: "Detering KM, Hancock AD, Reade MC, et al."
    title: "The impact of advance care planning on end of life care in elderly patients: randomised controlled trial"
    container: "BMJ"
    year: 2010
    detail: "340:c1345"
    pmid: "20332506"
    doi: "10.1136/bmj.c1345"
  - authors: "Crowley F, Belin S, Wang T, et al."
    title: "Advance care planning impact on caregivers and end-of-life care in advanced cancer"
    container: "Journal of the National Cancer Institute"
    year: 2026
    detail: "118(4):626-635"
    pmid: "41233979"
    doi: "10.1093/jnci/djaf331"
  - authors: "Nishikawa Y, Hiroyama N, Fukahori H, et al."
    title: "Advance care planning for adults with heart failure"
    container: "Cochrane Database of Systematic Reviews"
    year: 2020
    detail: "2(2):CD013022"
    pmid: "32104908"
    doi: "10.1002/14651858.CD013022.pub2"
  - authors: "Costantini M, Romoli V, Leo SD, et al."
    title: "Liverpool Care Pathway for patients with cancer in hospital: a cluster randomised trial"
    container: "Lancet"
    year: 2013
    detail: "383(9913):226-37"
    pmid: "24139708"
    doi: "10.1016/S0140-6736(13)61725-0"
  - authors: "Anik E, Hurlow A, Azizoddin D, et al."
    title: "Characterising trends in the initiation, timing, and completion of recommended summary plan for emergency care and treatment (ReSPECT) plans: Retrospective analysis of routine data from a large UK hospital trust"
    container: "Resuscitation"
    year: 2024
    detail: "200:110168"
    pmid: "38458416"
    doi: "10.1016/j.resuscitation.2024.110168"
  - authors: "Whidborne E, Taylor A, Scott-Green J, et al."
    title: "Resuscitation attempts in patients with do not attempt cardiopulmonary resuscitation decisions attended by emergency medical services: contributing factors and predictors"
    container: "British Paramedic Journal"
    year: 2026
    detail: "11(1):34-42"
    pmid: "42273538"
    doi: "10.29045/14784726.2026.6.11.1.34"
  - authors: "Pocock L, Morris R, French L, et al."
    title: "Underutilisation of EPaCCS (Electronic Palliative Care Coordination Systems) in end-of life-care: a cross-sectional study"
    container: "BMJ Supportive & Palliative Care"
    year: 2021
    pmid: "33837112"
    doi: "10.1136/bmjspcare-2020-002798"
  - authors: "Steinhauser KE, Christakis NA, Clipp EC, et al."
    title: "Factors considered important at the end of life by patients, family, physicians, and other care providers"
    container: "JAMA"
    year: 2000
    detail: "284(19):2476-82"
    pmid: "11074777"
    doi: "10.1001/jama.284.19.2476"
  - authors: "Virdun C, Luckett T, Lorenz K, et al."
    title: "Dying in the hospital setting: A meta-synthesis identifying the elements of end-of-life care that patients and their families describe as being important"
    container: "Palliative Medicine"
    year: 2016
    detail: "31(7):587-601"
    pmid: "27932631"
    doi: "10.1177/0269216316673547"
  - authors: "Gabb LT, Williamson LE, Evans CJ, et al."
    title: "Meaningfulness and quality of end of life for people with dementia: a systematic review and 'best-fit' framework synthesis"
    container: "Age and Ageing"
    year: 2026
    detail: "55(2)"
    pmid: "41734101"
    doi: "10.1093/ageing/afag032"
  - authors: "Seow H, Brazil K, Sussman J, et al."
    title: "Impact of community based, specialist palliative care teams on hospitalisations and emergency department visits late in life and hospital deaths: a pooled analysis"
    container: "BMJ"
    year: 2014
    detail: "348:g3496"
    pmid: "24906901"
    doi: "10.1136/bmj.g3496"
  - authors: "Bekelman JE, Halpern SD, Blankart CR, et al."
    title: "Comparison of Site of Death, Health Care Utilization, and Hospital Expenditures for Patients Dying With Cancer in 7 Developed Countries"
    container: "JAMA"
    year: 2016
    detail: "315(3):272-83"
    pmid: "26784775"
    doi: "10.1001/jama.2015.18603"
  - authors: "Finkelstein EA, Bhadelia A, Goh C, et al."
    title: "Cross Country Comparison of Expert Assessments of the Quality of Death and Dying 2021"
    container: "Journal of Pain and Symptom Management"
    year: 2021
    detail: "63(4):e419-e429"
    pmid: "34952169"
    doi: "10.1016/j.jpainsymman.2021.12.015"
  - authors: "Currow DC, Allingham S, Yates P, et al."
    title: "Improving national hospice/palliative care service symptom outcomes systematically through point-of-care data collection, structured feedback and benchmarking"
    container: "Supportive Care in Cancer : Official Journal of the Multinational Association of Supportive Care in Cancer"
    year: 2014
    detail: "23(2):307-15"
    pmid: "25063272"
    doi: "10.1007/s00520-014-2351-8"
  - authors: "Valentino TCO, Paiva CE, de Oliveira MA, et al."
    title: "Preference and actual place-of-death in advanced cancer: prospective longitudinal study"
    container: "BMJ Supportive & Palliative Care"
    year: 2023
    pmid: "37402541"
    doi: "10.1136/spcare-2023-004299"
  - authors: "Bakitas MA, Tosteson TD, Li Z, et al."
    title: "Early Versus Delayed Initiation of Concurrent Palliative Oncology Care: Patient Outcomes in the ENABLE III Randomized Controlled Trial"
    container: "Journal of Clinical Oncology : Official Journal of the American Society of Clinical Oncology"
    year: 2015
    detail: "33(13):1438-45"
    pmid: "25800768"
    doi: "10.1200/JCO.2014.58.6362"
  - authors: "Courtright KR, Madden V, Bayes B, et al."
    title: "Default Palliative Care Consultation for Seriously Ill Hospitalized Patients: A Pragmatic Cluster Randomized Trial"
    container: "JAMA"
    year: 2024
    detail: "331(3):224-232"
    pmid: "38227032"
    doi: "10.1001/jama.2023.25092"
  - authors: "Sachs GA, Johnson NM, Gao S, et al."
    title: "Palliative Care Program for Community-Dwelling Individuals With Dementia and Caregivers: The IN-PEACE Randomized Clinical Trial"
    container: "JAMA"
    year: 2025
    detail: "333(11):962-971"
    pmid: "39878993"
    doi: "10.1001/jama.2024.25845"
  - authors: "Mallon T, Schulze J, Dams J, et al."
    title: "Evaluating palliative care case conferences in primary care for patients with advanced non-malignant chronic conditions: a cluster-randomised controlled trial (KOPAL)"
    container: "Age and Ageing"
    year: 2024
    detail: "53(5)"
    pmid: "38783755"
    doi: "10.1093/ageing/afae100"
  - authors: "Miranda R, Smets T, Van Den Noortgate N, et al."
    title: "No difference in effects of 'PACE steps to success' palliative care program for nursing home residents with and without dementia: a pre-planned subgroup analysis of the seven-country PACE trial"
    container: "BMC Palliative Care"
    year: 2021
    detail: "20(1):39"
    pmid: "33678179"
    doi: "10.1186/s12904-021-00734-1"
  - authors: "Tropea J, Nestel D, Johnson C, et al."
    title: "Evaluation of IMproving Palliative care Education and Training Using Simulation in Dementia (IMPETUS-D) a staff simulation training intervention to improve palliative care of people with advanced dementia living in nursing homes: a cluster randomised controlled trial"
    container: "BMC Geriatrics"
    year: 2022
    detail: "22(1):127"
    pmid: "35164695"
    doi: "10.1186/s12877-022-02809-x"
  - authors: "de Nooijer K, Van Den Noortgate N, Pype P, et al."
    title: "Timely short-term specialised palliative home care for older people with frailty and their family: a mixed-methods pilot randomised controlled trial and process evaluation"
    container: "BMJ Open"
    year: 2025
    detail: "15(2):e077495"
    pmid: "39900422"
    doi: "10.1136/bmjopen-2023-077495"
  - authors: "Carpén TP, Nåhls NA, Nuutinen MSJ, et al."
    title: "The Impact of Specialist Palliative Care on the Utilization of Health Care Services at the End of Life Among Patients With Prostate Cancer: A Nationwide Register-based Study"
    container: "European Urology Open Science"
    year: 2026
    detail: "88:54-60"
    pmid: "42100443"
    doi: "10.1016/j.euros.2026.03.003"
  - authors: "UK Parliament"
    title: "Health and Care Act 2022, section 21 (palliative care commissioning duty; amends NHS Act 2006 s.3)"
    container: "legislation.gov.uk"
    year: 2022
    url: "https://www.legislation.gov.uk/ukpga/2022/31/section/21/enacted"
  - authors: "National Institute for Health and Care Excellence"
    title: "End of life care for adults: service delivery (NG142)"
    container: "NICE"
    year: 2019
    url: "https://www.nice.org.uk/guidance/ng142"
  - authors: "National Institute for Health and Care Excellence"
    title: "Care of dying adults in the last days of life (NG31)"
    container: "NICE"
    year: 2015
    url: "https://www.nice.org.uk/guidance/ng31"
  - authors: "Department of Health"
    title: "More care, less pathway: a review of the Liverpool Care Pathway"
    container: "GOV.UK"
    year: 2013
    url: "https://www.gov.uk/government/publications/review-of-liverpool-care-pathway-for-dying-patients"
  - authors: "van den Beuken-van Everdingen MH, Hochstenbach LM, Joosten EA, et al."
    title: "Update on Prevalence of Pain in Patients With Cancer: Systematic Review and Meta-Analysis"
    container: "Journal of pain and symptom management"
    year: 2016
    detail: "51(6):1070-1090.e9"
    pmid: "27112310"
    doi: "10.1016/j.jpainsymman.2015.12.340"
  - authors: "Mitchell SL, Teno JM, Kiely DK, et al."
    title: "The clinical course of advanced dementia"
    container: "The New England journal of medicine"
    year: 2009
    detail: "361(16):1529-38"
    pmid: "19828530"
    doi: "10.1056/NEJMoa0902234"
  - authors: "White N, Reid F, Harris A, et al."
    title: "A Systematic Review of Predictions of Survival in Palliative Care: How Accurate Are Clinicians and Who Are the Experts?"
    container: "PloS one"
    year: 2016
    detail: "11(8):e0161407"
    pmid: "27560380"
    doi: "10.1371/journal.pone.0161407"
  - authors: "Prigerson HG, Bao Y, Shah MA, et al."
    title: "Chemotherapy Use, Performance Status, and Quality of Life at the End of Life"
    container: "JAMA oncology"
    year: 2015
    detail: "1(6):778-84"
    pmid: "26203912"
    doi: "10.1001/jamaoncol.2015.2378"
  - authors: "Bajwah S, Oluyase AO, Yi D, et al."
    title: "The effectiveness and cost-effectiveness of hospital-based specialist palliative care for adults with advanced illness and their caregivers"
    container: "The Cochrane database of systematic reviews"
    year: 2020
    detail: "9(9):CD012780"
    pmid: "32996586"
    doi: "10.1002/14651858.CD012780.pub2"
  - authors: "Haroen H, Maulana S, Harun H, et al."
    title: "The benefits of early palliative care on psychological well-being, functional status, and health-related quality of life among cancer patients and their caregivers: a systematic review and meta-analysis"
    container: "BMC palliative care"
    year: 2025
    detail: "24(1):120"
    pmid: "40296046"
    doi: "10.1186/s12904-025-01737-y"
  - authors: "Temel JS, Greer JA, El-Jawahri A, et al."
    title: "Effects of Early Integrated Palliative Care in Patients With Lung and GI Cancer: A Randomized Clinical Trial"
    container: "Journal of clinical oncology : official journal of the American Society of Clinical Oncology"
    year: 2017
    detail: "35(8):834-841"
    pmid: "28029308"
    doi: "10.1200/JCO.2016.70.5046"
  - authors: "Zimmermann C, Swami N, Krzyzanowska M, et al."
    title: "Early palliative care for patients with advanced cancer: a cluster-randomised controlled trial"
    container: "Lancet (London, England)"
    year: 2014
    detail: "383(9930):1721-30"
    pmid: "24559581"
    doi: "10.1016/S0140-6736(13)62416-2"
  - authors: "Rogers JG, Patel CB, Mentz RJ, et al."
    title: "Palliative Care in Heart Failure: The PAL-HF Randomized, Controlled Clinical Trial"
    container: "Journal of the American College of Cardiology"
    year: 2017
    detail: "70(3):331-341"
    pmid: "28705314"
    doi: "10.1016/j.jacc.2017.05.030"
  - authors: "Higginson IJ, Bausewein C, Reilly CC, et al."
    title: "An integrated palliative and respiratory care service for patients with advanced disease and refractory breathlessness: a randomised controlled trial"
    container: "The Lancet. Respiratory medicine"
    year: 2014
    detail: "2(12):979-87"
    pmid: "25465642"
    doi: "10.1016/S2213-2600(14)70226-7"
  - authors: "Gabbard J, Pajewski NM, Callahan KE, et al."
    title: "Effectiveness of a Nurse-Led Multidisciplinary Intervention vs Usual Care on Advance Care Planning for Vulnerable Older Adults in an Accountable Care Organization: A Randomized Clinical Trial"
    container: "JAMA internal medicine"
    year: 2021
    detail: "181(3):361-369"
    pmid: "33427851"
    doi: "10.1001/jamainternmed.2020.5950"
  - authors: "Zhang S, Li J, Zhang Y, et al."
    title: "Effects of advance care planning for patients with advanced cancer: A meta-analysis of randomized controlled studies"
    container: "International journal of nursing studies"
    year: 2025
    detail: "168:105096"
    pmid: "40378812"
    doi: "10.1016/j.ijnurstu.2025.105096"
  - authors: "Volandes AE, Bohossian H, Chang Y, et al."
    title: "Effect of Emergency Department-Initiated Video-Enhanced Advance Care Planning on Documentation and Goal-Concordant Care: A Randomized Clinical Trial"
    container: "Journal of general internal medicine"
    year: 2026
    pmid: "41998266"
    doi: "10.1007/s11606-026-10406-6"
  - authors: "Mitchell SL, Volandes AE, Gutman R, et al."
    title: "Advance Care Planning Video Intervention Among Long-Stay Nursing Home Residents: A Pragmatic Cluster Randomized Clinical Trial"
    container: "JAMA internal medicine"
    year: 2020
    detail: "180(8):1070-1078"
    pmid: "32628258"
    doi: "10.1001/jamainternmed.2020.2366"
  - authors: "Virdun C, Luckett T, Davidson PM, et al."
    title: "Dying in the hospital setting: A systematic review of quantitative studies identifying the elements of end-of-life care that patients and their families rank as being most important"
    container: "Palliative medicine"
    year: 2015
    detail: "29(9):774-96"
    pmid: "25921707"
    doi: "10.1177/0269216315583032"
  - authors: "Gonella S, Basso I, De Marinis MG, et al."
    title: "Good end-of-life care in nursing home according to the family carers' perspective: A systematic review of qualitative findings"
    container: "Palliative medicine"
    year: 2019
    detail: "33(6):589-606"
    pmid: "30969160"
    doi: "10.1177/0269216319840275"
  - authors: "Silies KT, Köpke S, Schnakenberg R"
    title: "Informal caregivers and advance care planning: systematic review with qualitative meta-synthesis"
    container: "BMJ supportive & palliative care"
    year: 2021
    pmid: "33952583"
    doi: "10.1136/bmjspcare-2021-003095"
  - authors: "Morgan T, Bharmal A, Duschinsky R, et al."
    title: "Experiences of oldest-old caregivers whose partner is approaching end-of-life: A mixed-method systematic review and narrative synthesis"
    container: "PloS one"
    year: 2020
    detail: "15(6):e0232401"
    pmid: "32516312"
    doi: "10.1371/journal.pone.0232401"
  - authors: "Slowther AM, Harlock J, Bernstein CJ, et al."
    title: "Using the Recommended Summary Plan for Emergency Care and Treatment in Primary Care: a mixed methods study"
    container: "Health and social care delivery research"
    year: 2024
    detail: "12(42):1-155"
    pmid: "39487818"
    doi: "10.3310/NVTF7521"
  - authors: "Russell AM, Lovell JM, Harlock J, et al."
    title: "Autonomy & advocacy in planning for a medical emergency: Adults with a learning disability and family carers' experiences and perceptions of the Recommended Summary Plan for Emergency Care and Treatment (ReSPECT) process"
    container: "NIHR open research"
    year: 2024
    detail: "4:8"
    pmid: "39445122"
    doi: "10.3310/nihropenres.13555.2"
  - authors: "Huxley CJ, Eli K, Hawkes CA, et al."
    title: "Are completed ReSPECT plans facilitating person-centred care? An evaluation of completed plans in UK general practice"
    container: "Resuscitation plus"
    year: 2024
    detail: "20:100780"
    pmid: "39364226"
    doi: "10.1016/j.resplu.2024.100780"
  - authors: "Thomas K, Noble B"
    title: "Improving the delivery of palliative care in general practice: an evaluation of the first phase of the Gold Standards Framework"
    container: "Palliative medicine"
    year: 2007
    detail: "21(1):49-53"
    pmid: "17169960"
    doi: "10.1177/0269216306072501"
  - authors: "Leniz J, Higginson IJ, Yi D, et al."
    title: "Identification of palliative care needs among people with dementia and its association with acute hospital care and community service use at the end-of-life: A retrospective cohort study using linked primary, community and secondary care data"
    container: "Palliative medicine"
    year: 2021
    detail: "35(9):1691-1700"
    pmid: "34053356"
    doi: "10.1177/02692163211019897"
  - authors: "Alied M, Law-Clucas S, Allsop MJ, et al."
    title: "Evaluation of Electronic Palliative Care Coordination Systems to support advance care planning for people living with life-threatening conditions (PREPARE): protocol for a multicentre observational study using routinely collected primary and secondary care data in England"
    container: "BMJ open"
    year: 2025
    detail: "15(3):e093175"
    pmid: "40044196"
    doi: "10.1136/bmjopen-2024-093175"
  - authors: "Quinn KL, Stukel T, Stall NM, et al."
    title: "Association between palliative care and healthcare outcomes among adults with terminal non-cancer illness: population based matched cohort study"
    container: "BMJ (Clinical research ed.)"
    year: 2020
    detail: "370:m2257"
    pmid: "32631907"
    doi: "10.1136/bmj.m2257"
  - authors: "Gomes B, Calanzani N, Gysels M, et al."
    title: "Heterogeneity and changes in preferences for dying at home: a systematic review"
    container: "BMC palliative care"
    year: 2013
    detail: "12:7"
    pmid: "23414145"
    doi: "10.1186/1472-684X-12-7"
  - authors: "Pinto S, Lopes S, de Sousa AB, et al."
    title: "Patient and Family Preferences About Place of End-of-Life Care and Death: An Umbrella Review"
    container: "Journal of pain and symptom management"
    year: 2024
    detail: "67(5):e439-e452"
    pmid: "38237790"
    doi: "10.1016/j.jpainsymman.2024.01.014"
  - authors: "Murali S, Poco LC, Malhotra C"
    title: "Instability in End-of-Life Goals and Preferences of Patients Who Are Seriously Ill: A Systematic Review"
    container: "JAMA network open"
    year: 2025
    detail: "8(11):e2541264"
    pmid: "41236741"
    doi: "10.1001/jamanetworkopen.2025.41264"
  - authors: "May P, Normand C, Cassel JB, et al."
    title: "Economics of Palliative Care for Hospitalized Adults With Serious Illness: A Meta-analysis"
    container: "JAMA internal medicine"
    year: 2018
    detail: "178(6):820-829"
    pmid: "29710177"
    doi: "10.1001/jamainternmed.2018.0750"
  - authors: "Crooks J, Rizk N, Simpson-Greene C, et al."
    title: "Evaluating outcomes of advance care planning interventions for adults living with advanced illness and people close to them: A systematic meta-review"
    container: "Palliative medicine"
    year: 2025
    detail: "39(8):833-848"
    pmid: "40537886"
    doi: "10.1177/02692163251344428"
  - authors: "Burks CE, Salaami O, Cantrell SE, et al."
    title: "A Systematic Review of the Effects of Advance Care Planning Interventions in Nursing Homes"
    container: "Journal of the American Medical Directors Association"
    year: 2023
    pmid: "39491923"
    doi: "10.1016/j.jamda.2023.09.018"
  - authors: "Kim M, Mun M, Lee H, et al."
    title: "Association Between Advance Care Planning and Place of Death: A Systematic Review and Meta-Analysis"
    container: "Worldviews on evidence-based nursing"
    year: 2026
    detail: "23(5):e70179"
    pmid: "42867273"
    doi: "10.1111/wvn.70179"
  - authors: "Reguillo AC, Ruano RS, Cortés JB, et al."
    title: "Relationship Between the Preferred Place of Death in Patients' Health Records and the Actual Location of Death in Home Palliative Care: A Retrospective Cohort Study"
    container: "Healthcare (Basel, Switzerland)"
    year: 2026
    detail: "14(8)"
    pmid: "42072943"
    doi: "10.3390/healthcare14081043"
---

## The standing claim

Palliative care is the domain where the measure of success is least like a hospital's measures, and where the evidence is clearest about direction and least impressive about size. In cancer, palliative care given alongside treatment improves quality of life a little, at low certainty because none of the trials can be blinded, and there is no evidence that it shortens life, which is the fear that keeps it late. Home-based end-of-life care makes dying at home more likely, at high certainty. Outside cancer, where most people now die, the pooled trials show fewer hospital admissions and emergency visits but no clear gain in quality of life, and the newest trials in dementia and frailty are mostly null on their main outcome. Advance care planning reliably produces documents; whether it makes care match what people wanted is not yet shown. The lever the evidence supports is getting palliative care in at all, for the people who die without it, not shaving weeks off the start for those who already get it.

## What the last year of life looks like

In England between seven and eight in ten deaths come with needs that palliative care addresses, on estimates from all deaths in 2006 to 2008 (Murtagh et al., 2013), and the number is projected to rise by between a quarter and two fifths by 2040, with dementia deaths alone rising from about 59,000 to 219,000 a year (Etkind et al., 2017). Need here is inferred from cause of death, not measured in people, so these are graded **moderate**, and the projection as a model.

People do not die along one path. In a cohort of 4,190 older decedents, those dying of cancer were largely independent until the last three months, those with organ failure fluctuated and declined, and frail older people were dependent throughout their final year and most dependent in its last month (Lunney et al., 2003). The services built for the first path, a short, recognisable terminal phase, fit the third badly. Between 2004 and 2014 deaths in England and Wales moved out of hospital, from 57.9% to 48.1%, while care-home deaths rose to 21.2%; on the trend, the care home becomes the commonest place of death by 2040 (Bone et al., 2017). And the gradient by deprivation is steady: people in the most deprived neighbourhoods are more likely to die in hospital than at home (OR 1.30) and less likely to receive specialist palliative care (OR 1.13), with every step of deprivation adding a little (Davies et al., 2019).

## What hospital-centred care does near death

A third or more of older people near the end of life in hospital receive treatment that cannot benefit them (Cardona-Morrell et al., 2016). In one US cohort of people with advanced cancer, dying in intensive care rather than at home with hospice went with more post-traumatic stress in the bereaved carer (21.1% against 4.4%), and dying in hospital with more prolonged grief (21.6% against 5.2%) (Wright et al., 2010); aggressive care went with worse final weeks and more carer depression (Wright et al., 2008). These figures are real, but they come from what is very probably one cohort, the subgroups are small, and the people who die in intensive care are not the people who die at home. They are graded **low**: the direction is plausible and consistent, the size of any causal effect is not known.

For frail people, resuscitation after an in-hospital cardiac arrest usually ends in death before discharge. Frailty roughly triples the odds (adjusted OR 2.93), at high certainty on GRADE's rules for prognostic factors (Mowbray et al., 2021), and in one cohort of 324 people aged 65 or over, in-hospital death after resuscitation rose from 54% among the least frail to 84% among the most (Hu et al., 2022). That is the base rate a resuscitation conversation should start from.

## What the evidence settles

**In cancer, palliative care alongside treatment helps a little.** Across 43 trials of palliative care interventions, quality of life improved (SMD 0.46 at one to three months) and the result survived restriction to the five trials least open to bias (SMD 0.20), though the symptom result did not; survival was unchanged (HR 0.90, 0.69 to 1.17) (Kavalieratos et al., 2016). The Cochrane review of early palliative care in advanced cancer found the same small benefit at low certainty (SMD 0.27) (Haun et al., 2017). The landmark trial, 151 people with metastatic lung cancer, found better quality of life, fewer depressive symptoms and less aggressive end-of-life care with palliative care from diagnosis (Temel et al., 2010), but the Danish trial of 297 people with metastatic cancer found no effect on any symptom or problem, only on satisfaction with care (Johnsen et al., 2019), and pooled, depression is not significantly reduced. So the benefit is to quality of life, not established for mood, and modest.

**Outside cancer the pattern is different.** A meta-analysis of 28 trials in chronic non-cancer illness, 13,664 people with a mean age of 74, found palliative care went with fewer hospitalisations (38% against 42%; OR 0.80) and less emergency department use (OR 0.82) and a modestly lower symptom burden, but no significant difference in quality of life (Quinn et al., 2020). Ten of those trials were in heart failure. This is graded **low** for acute care use and **very low** for quality of life, which is inconsistent and not shown.

**Home-based end-of-life care gets people home.** The Cochrane review of home-based end-of-life care against hospital or hospice care found dying at home more likely (RR 1.31, 1.12 to 1.52) at **high** certainty (Shepperd et al., 2021); the wider review of home palliative care, mostly in cancer, found an odds ratio of 2.21, small reductions in symptom burden, conflicting evidence on quality of life (six trials and one before-and-after study) and no effect on carers' grief (Gomes et al., 2013). Its effect on symptoms and on cost is uncertain.

**Advance care planning produces paperwork reliably and outcomes rarely.** The largest trial, ACTION, put scripted planning conversations with trained facilitators into 23 hospitals in six countries for 1,117 people with advanced cancer: quality of life and symptoms did not change, specialist palliative care rose (37% against 27%), and 16% found the conversations distressing (Korfage et al., 2020). In frail Dutch people aged 75 and over, the same model raised completion of advance directives from 34% to 93% and changed nothing else, including care use (Overbeek et al., 2018). Whether planning makes care match what people wanted is less clear. In one Australian trial of inpatients aged 80 or over, wishes were known and followed in 86% of those who died against 30% (Detering et al., 2010), and a 2026 trial found bereaved carers reported goal-concordant care in 95.8% after facilitated planning against 75.5% after self-directed planning (Crowley et al., 2026); but these are small, and the Cochrane review in heart failure rates concordance very low certainty (Nishikawa et al., 2020). Graded **low**: the conversation may matter, the form alone does not.

## What people say matters

When seriously ill people, bereaved relatives and clinicians were asked what matters at the end of life, they agreed on freedom from pain, preparation for death, a sense of completion, a say in treatment and being treated as a whole person; dying at home ranked last of nine attributes (Steinhauser et al., 2000). For people dying in hospital and their families, good care means expert care, effective communication and shared decision-making, respect and compassion, an adequate environment, family involvement and help with financial affairs, with patients adding the maintenance of their sense of self (Virdun et al., 2016). For people dying with dementia, a review of 60 studies found five themes: changing identity, bodily comfort, connection and relationships, recognition of the spiritual self, and contribution and legacy (Gabb et al., 2026). These are graded **moderate** for the syntheses and **low** for the single survey, which is US and from 1999. They matter here because they are the outcomes the services should be measured on, and none of them is what the national figures count.

## What the NHS asks, and what it measures

Since July 2022 an integrated care board must arrange palliative care "as the board considers are appropriate" and "to such extent as it considers necessary" (Health and Care Act 2022, s.21): a duty to commission, with the extent left to each board, and no national evaluation of what it has changed. NICE NG142 (2019) sets the service model: systems to identify adults likely to be approaching the end of life, naming the Gold Standards Framework, the Amber Care Bundle and SPICT as example tools; holistic needs assessment; support for carers; advance care planning; care coordination in primary care and in hospital; smooth transfer between settings; out-of-hours care; and access to highly skilled practitioners when needed. NICE NG31 (2015) sets clinical care for the last two to three days of life: recognising dying and documenting why, shared decisions, hydration, stopping medicines that no longer help, and individualised anticipatory prescribing.

**The tools exist; what they achieve is mostly unmeasured.** In one large hospital trust, a ReSPECT emergency care plan was made in 4.2% of admissions in 2019 and 6.9% in 2021, a median of 41 days before death (Anik et al., 2024). In one regional ambulance service in 2024, 20% of people with a do-not-resuscitate decision had some resuscitation attempt, most begun on a call handler's instructions, and attempts were less likely where an end-of-life single point of access existed (adjusted OR 0.32) (Whidborne et al., 2026). In 20 general practices in one area, 18% of people who died had an electronic palliative care coordination record, people dying of non-cancer causes less often (Pocock et al., 2021). None of these is a national measure, and none asks whether care matched what the person wanted.

**National adoption is not evidence of benefit, and this domain has the case that proves it.** The Liverpool Care Pathway spread across the NHS without a controlled test in England, and was phased out after an independent review chaired by Baroness Neuberger, published by the Department of Health on 15 July 2013, which recommended replacing it with an individual end-of-life care plan and ending incentive payments for its use. NICE's account is that the concerns, unreviewed diagnoses of dying, oversedation, and hydration and medicines withheld, often came from poor implementation rather than the pathway itself. The one cluster-randomised trial read here, of an Italian adaptation in 16 cancer wards, found no difference in families' rating of overall care (Costantini et al., 2013).

## What good looks like, chosen on outcomes

We define good by what the people it is for say matters, care that relieves suffering and matches their wishes, and choose exemplars on evidence that a model moves those outcomes, not on reputation.

**The exemplar is a model, not a country: palliative care delivered where people live, by a team that can be reached at any hour.** It is the configuration with high-certainty evidence on one outcome people value, dying at home when they want to (Shepperd et al., 2021). The strongest real-world version read here is Ontario's community specialist palliative care teams: among 3,109 people cared for by 11 such teams, about 80% with cancer, matched by propensity score to 3,109 who were not, the risk of dying in hospital was halved (16.2% against 28.6%) (Seow et al., 2014). That is observational and mostly cancer, which is the limit on how far it travels to the frail and to dementia.

**The United Kingdom's high ranking is reputation, not outcome, and this page no longer treats it as the benchmark.** The UK received an A in a 2021 expert assessment of 81 countries (Finkelstein et al., 2021), but that is country experts rating their own systems. On the one hard outcome compared across countries, England had 41.7% of cancer deaths over 65 in acute hospitals in 2010, against 29.4% in the Netherlands and 22.2% in the United States, while spending the least on hospital care in the last six months (Bekelman et al., 2016). The United States reaches its low figure with intensive care for 40.3% of decedents, so a low hospital-death rate is not by itself good care. These data are now sixteen years old.

**Australia shows what national measurement of the right outcome looks like.** Every service in its Palliative Care Outcomes Collaboration records patient-reported symptoms and problems at the point of care and is benchmarked nationally; across 30 services and 19,747 patients, 85% with cancer, outcomes improved in every domain except pain over three years (Currow et al., 2014). The design is uncontrolled before-and-after, so the improvement is graded **very low** as an effect. The point worth importing is the measurement, which England does not have.

## Who it has not yet been shown to help

The trials in dementia and frailty now exist, and they are mostly null on their main outcome. In IN-PEACE, 201 people with moderate to severe dementia living at home, a palliative care programme did not change neuropsychiatric symptoms over two years, though emergency visits and admissions fell (RR 0.45) (Sachs et al., 2025). Specialist palliative case conferences for heart failure, COPD and dementia in 49 German practices did not reduce admissions (Mallon et al., 2024). A palliative care programme in 78 nursing homes in seven countries did not improve comfort in the last week of life, for residents with or without dementia (Miranda et al., 2021), and dementia palliative training in 24 Australian nursing homes did not reduce hospital transfers (Tropea et al., 2022). Short-term specialist palliative home care for frail older people in Belgium did not change symptoms, and most patients received one visit (de Nooijer et al., 2025). Several of these trials failed to deliver what they tested, so the honest reading is not that palliative care cannot help these people but that the models built for cancer have not been shown to transfer. The most consistent signal across them is fewer hospital episodes; better comfort is not shown.

## Earlier: the claim inside the slogan

"Earlier palliative care" carries two claims. That palliative care from diagnosis, rather than at the end or on request, helps in advanced cancer is mostly supported (Temel et al., 2010), at low certainty, with one of four trials null. That moving the same care a few months earlier helps has been tested once: in 207 people with advanced cancer, starting at once rather than three months later made no difference to quality of life, symptoms, mood or hospital use, though one-year survival was 63% against 48% (Bakitas et al., 2015). A national Finnish register found that men with prostate cancer who saw a specialist more than 30 days before death were hospitalised less in their final month (21% against 38%), with no data on how ill they were or what they wanted (Carpén et al., 2026). And when 11 US hospitals made a palliative consultation the default for older inpatients with COPD, dementia or kidney failure, consultations rose from 17% to 44% but stays did not shorten (Courtright et al., 2024). Integration is the lever; timing within it is not shown to be.

## Through the lenses

This is the purest **use-value** domain in the publication. The measure is the lived quality of the time that remains and whether care matched what the person wanted, not bed-days or activity units, and the national figures count neither. McGilchrist's caution is sharpest here: a good death cannot be decomposed into measurable variables. The trials make the point unintentionally, because the advance-care-planning form, which is countable, moved in every trial, while the outcomes people name, comfort and care that matches their wishes, mostly did not. The conversation is the intervention and the form is only the trace it leaves, which is the illness-versus-disease distinction (Kleinman) in its plainest clinical form. Place of death is the same kind of trace: people who prefer home in general often choose hospital if their symptoms are severe (Valentino et al., 2023), so a home-death rate measures where people died, not whether they were cared for as they wished. Cross-domain, this meets acute frailty ([D01](/domain/d01/)) at the frailty–palliative boundary, where resuscitation outcomes in frailty make the case for the conversation, and OPAT ([D05](/domain/d05/)) at the question of what treatment is worth delivering near the end of life.

{{< vat-profile "domain" "D03" >}}

## Confidence and limits

The statutory duty is firm in word and discretionary in extent. The quality-of-life benefit in cancer is low certainty because the trials cannot be blinded, and the reviews' own GRADE says so. The non-cancer evidence is dominated by heart failure. The harms of hospital-centred care rest on observational cohorts, very probably one in the case of the US carer figures, that cannot separate place from who ends up there. The international comparison of place of death is from 2010. The national audit of hospital deaths (NACEL) and the national framework for 2021 to 2026 could not be read at source in this assessment, and nothing here describes their content.

## What we are watching

Whether the statutory duty becomes funded provision, measured; whether the NHS adopts a patient-reported outcome measure at the point of care, as Australia has; whether any palliative model is shown to improve comfort or concordance for people dying with dementia or frailty, rather than only reducing hospital use; whether the deprivation gradient in place of death and specialist care narrows; and whether care-home capacity keeps pace with the care home becoming the commonest place of death.
