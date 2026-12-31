---
title: "Acute Frailty"
domain_code: "D01"
description: "Geriatric assessment and care in hospital keep more older people alive and at home; the NHS's clocks around it are consensus, and its measures count flow rather than outcomes"
assessment:
  version: 3
  assessed: "2026-10-19"
  next_review: "2027-01"
  prior_versions:
    - version: 2
      assessed: "2026-10-18"
      note: "Rewritten on the D01 foundations. Adds the settled trial evidence beyond CGA (acute geriatric units, delirium prevention, early exercise, medication review, orthogeriatrics, hospital at home), what the national standards ask and what they measure, the measured gap between frailty policy and bedside assessment, and international comparators assessed on outcomes rather than described from design. NICE QS136 is no longer cited, because it could not be re-read at source"
      url: "/assessments/d01-v2/"
    - version: 1
      assessed: "2026-06-18"
      note: "Re-assessed under the pattern grading criteria v0.3. The standing claim now separates what trials show (assessment started on admission) from what they do not (that timing is the lever); 'lower cost' is withdrawn because the Cochrane review finds assessment may cost slightly more; four unverifiable figures are removed; the Model Acute Pathway is dated 2026, not 2024"
      url: "/assessments/d01-v1/"
foundations:
  built: "2026-10-19"
  record: "https://github.com/The-Value-Forge/tvf-pipeline-spike/blob/main/docs/audits/d01-foundations-2026-10.md"
  titles:
    natural_history: "What an acute admission does to older people with frailty"
  reading: "An acute admission is dangerous for a frail older person: about three in ten leave less able to manage daily life than before they fell ill, rising to six in ten over the age of 90; most able-bodied older inpatients spend most of the day in bed; and one in four has delirium. Part of that loss starts with the illness before admission, and part is caused by what happens in hospital, where lying in bed, imposed bed rest and delirium are the measurable harms. The content of good acute frailty care rests on trials: geriatric assessment, ward-based geriatric care, delirium prevention and early movement. The clocks the NHS sets around it (30 minutes, 1 hour, 6 hours, 70 hours a week) rest on professional consensus, and no study tests them. The national measures count speed and flow, not whether people end up alive, at home and able to do what matters to them; NHS England's own 2026 guide says its frailty metrics are not nationally mandated or collected. Abroad, the strongest signal is how deeply geriatricians are involved, not the badge a service carries."
  natural_history:
    - id: D01-natural_history-0
      claim: "About three in ten older people admitted to an acute hospital go home less able to manage daily life (washing, dressing, getting to the toilet) than they were before they became ill. The rate has not fallen as stays have shortened."
      claim_type: natural_history
      confidence: moderate
      outcome: "Daily activities"
      evidence: "Meta-analysis of cohorts and trials, 7,375 people aged 65 or over in acute medical and surgical care: 30% (95% CI 24% to 33%). Down from high for large heterogeneity, partly because daily activities were measured in different ways (Loyd et al., 2019)."
      pmids: ["31734122"]
    - id: D01-natural_history-1
      claim: "The risk climbs steeply with age and with frailty: from 23% of people aged 70 to 74 to 63% of those aged 90 or over, and, after an admission, new disability within a month in 35% of frail older people against 5% of those who are not frail."
      claim_type: natural_history
      confidence: moderate
      outcome: "Daily activities"
      evidence: "Cohort of 2,293 medical inpatients aged 70 or over (Covinsky et al., 2003); community cohort of 754 people aged 70 or over followed monthly for ten years (Gill et al., 2010). Both from the United States, the first from the 1990s."
      pmids: ["12657063", "21045098"]
    - id: D01-natural_history-2
      claim: "Much of the loss is already there when the person arrives. Of the 35% who left worse than two weeks before admission, two thirds had declined during the illness before admission and did not recover; a third lost function for the first time in hospital. A further 20% declined before admission and recovered during the stay."
      claim_type: natural_history
      confidence: moderate
      outcome: "Daily activities"
      evidence: "One two-hospital cohort of 2,293 people; function two weeks before admission was recalled, sometimes by a relative (Covinsky et al., 2003). The illness that leads to admission, not only the stay, drives the decline."
      pmids: ["12657063"]
    - id: D01-natural_history-3
      claim: "Older inpatients who can walk spend most of their stay lying in bed: 83% of the time in one study, a median of 17 hours a day in another, with a median of about 43 minutes a day on their feet."
      claim_type: natural_history
      confidence: moderate
      outcome: "Time upright"
      evidence: "Two accelerometer cohorts, 45 men in a United States veterans hospital and 43 medical patients in Denmark; small, but closely consistent (Brown et al., 2009; Pedersen et al., 2012)."
      pmids: ["19682121", "22972940"]
    - id: D01-natural_history-4
      claim: "About one in four older medical inpatients has delirium, and the rate has not changed in forty years."
      claim_type: natural_history
      confidence: moderate
      outcome: "Delirium"
      evidence: "Meta-analysis of 33 studies using standard diagnostic criteria: 23% (95% CI 19% to 26%), no change from 1980 to 2019; adult medical inpatients, not only older people, with signs of growing publication bias (Gibb et al., 2020)."
      pmids: ["32239173"]
    - id: D01-natural_history-5
      claim: "After new disability in hospital, recovery within a year is the minority outcome: of people discharged with new or added disability, 41% had died at a year, 29% were alive but not recovered and 30% were back to where they had been. Some recover later."
      claim_type: natural_history
      confidence: low
      outcome: "Recovery and death"
      evidence: "One cohort of people aged 70 or over admitted to general medicine in 1993 to 1998 (Boyd et al., 2008). Graded low, the more cautious of two passes, because it is a single, older cohort, and recovery continues past a year: among disabled older women who declined after a hospital stay, half recovered fully within 30 months (Boyd et al., 2009)."
      pmids: ["19093915", "19694869"]
    - id: D01-natural_history-6
      claim: "Frail older inpatients die more often, go home less often and come back sooner than those who are not frail."
      claim_type: natural_history
      confidence: moderate
      outcome: "Death, home, readmission"
      evidence: "Meta-analysis of 57 cohorts: death RR 2.26, discharge home RR 0.79, readmission at 30 days RR 1.47 (Kamo et al., 2026). In over a million older people in English hospitals, the fifth with the highest Hospital Frailty Risk Score had 30-day mortality OR 1.71 and long stay OR 6.03, though the score predicts poorly for any one person (Gilbert et al., 2018). Same direction everywhere; the size varies widely."
      pmids: ["42642794", "29706364"]
  setting_harms:
    - id: D01-setting_harms-0
      claim: "Bed rest itself takes strength and fitness from older people: ten days in bed cut leg strength by about 13% and aerobic capacity by 12% in healthy volunteers in their late sixties. Their scores on everyday physical tasks did not change."
      claim_type: exposure_harm
      confidence: moderate
      outcome: "Strength and fitness"
      evidence: "Experiment, 11 healthy volunteers aged about 67, no control group (Kortebein et al., 2008). Direct evidence that bed rest causes the loss; indirect for frail people who are also ill, and in acutely admitted patients a meta-analysis found no significant fall in grip strength or muscle mass over the stay (Van Ancum et al., 2017). Low as applied to frail inpatients."
      pmids: ["18948558", "28286250"]
    - id: D01-setting_harms-1
      claim: "Older inpatients who barely move do far worse, in a graded way, and much of their immobility is imposed rather than needed: a third had bed rest ordered, and nearly 60% of bed-rest episodes in the least mobile had no recorded medical reason."
      claim_type: exposure_harm
      confidence: low
      outcome: "Function, care home, death"
      evidence: "Cohort of 498 medical inpatients aged 70 or over: low mobility against high, loss of daily activities OR 5.6, new care-home admission OR 6.0, death OR 34.3 (Brown et al., 2004). In a path analysis of 684 patients, in-hospital mobility was the strongest process factor in decline, and length of stay itself had a small direct effect (Zisberg et al., 2015). Sicker people move less, so the size of the link overstates the cause; an odds ratio of 34 for death is itself a sign of confounding."
      pmids: ["15271112", "25597557"]
    - id: D01-setting_harms-2
      claim: "Long waits for a bed are linked to more deaths and more delirium, rising with the length of the wait: from five hours onwards in England, a night on an emergency-department trolley in France, and over ten hours for delirium."
      claim_type: exposure_harm
      confidence: low
      outcome: "Death, delirium"
      evidence: "England, all ages, 5.2 million admissions: deaths within 30 days rose with every hour from five to twelve, one extra death per 82 patients delayed beyond six to eight hours (Jones et al., 2022). France, 97 departments, people aged 75 or over: in-hospital mortality 15.7% against 11.1% after a night in the department, aRR 1.39 (Roussel et al., 2023). Time to the geriatric ward: death or loss of function at six months rose from 42% to 71% across quarters (Bannelier et al., 2025). Against: a meta-analysis of 52 studies found harm only beyond 24 hours in patients going to intensive care (Lauque et al., 2022). Upgraded for dose-response, downgraded for inconsistency; sicker patients wait longer."
      pmids: ["35042695", "37930696", "40229528", "27160482", "36614835"]
    - id: D01-setting_harms-3
      claim: "Delirium goes with later death and care-home admission even after allowing for age, illness and prior dementia, and probably with later dementia."
      claim_type: exposure_harm
      confidence: low
      outcome: "Death, care home, dementia"
      evidence: "Meta-analysis of high-quality studies adjusted for age, sex, comorbidity or severity and baseline dementia: death HR 1.95, institutionalisation OR 2.41; dementia OR 12.5 but from two studies with a confidence interval from 1.9 to 84 (Witlox et al., 2010). Death and care home sit at the upper end of low; dementia at low."
      pmids: ["20664045"]
    - id: D01-setting_harms-4
      claim: "Staying longer than necessary while waiting to leave is linked to death, infection, low mood and lost mobility."
      claim_type: exposure_harm
      confidence: very_low
      outcome: "Death, infection, mobility"
      evidence: "Mixed-methods review of 35 studies in OECD countries; seven of its ten quantitative studies were of low or moderate quality and the authors urge caution (Rojas-García et al., 2017). People whose discharge is delayed are frailer and more dependent to begin with, which is often why they wait."
      pmids: ["28898930"]
  settled:
    - id: D01-settled-0
      claim: "Comprehensive geriatric assessment for older people in hospital, on a geriatric ward or by a mobile team, makes it more likely they are alive and in their own home 3 to 12 months later (about 60 in 100 against 56 in 100), because fewer move into a care home; it does not change mortality or dependence, and may cost slightly more. Most trials of this outcome began assessment after the first 72 hours, so they show that assessment works, not that it must start at the front door."
      claim_type: effect
      confidence: high
      confidence_history:
        - date: "2026-11-21"
          confidence: high
          note: "Reworded to match its source. It said assessment \"started on admission\"; most trials of living at home began it after the first 72 hours. Confidence unchanged."
      outcome: "Alive and at home (neither dead nor in a care home)"
      evidence: "Cochrane review, 29 trials in nine mostly high-income countries, 13,766 people; living at home from 16 trials, 6,799 people, high certainty (Ellis et al., 2017)"
      pmids: ["28898390"]
      vat:
        reaches: place
        person: unmeasured
        cost: unmeasured
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "Alive and in own home at 3 to 12 months rose (RR 1.06) and nursing-home admission fell (RR 0.80), with no difference in mortality or dependence; no person-judged outcome is reported beyond a QALY gain of 0.012 whose interval crosses zero, and length of stay was not pooled."
        falsifier: "A trial of geriatric assessment on admission that measured goal attainment or self-rated quality of life and found no difference, or a pooled analysis finding no difference in living at home."
    - id: D01-settled-1
      claim: "Acute geriatric units that take patients in the acute phase reduce functional decline at discharge and make living at home afterwards more likely, without changing mortality. They also go with fewer falls and less delirium."
      claim_type: effect
      confidence: moderate
      outcome: "Function and home"
      evidence: "Two meta-analyses, 11 and 13 studies, mixed designs (Baztán et al., 2009; Fox et al., 2012)"
      pmids: ["19164393", "23176020"]
      vat:
        reaches: harm
        person: unmeasured
        cost: reduced
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "Acute geriatric unit care went with fewer falls (RR 0.51), less delirium (RR 0.73), less functional decline from pre-admission status, more discharges home and a stay shorter by about 0.6 days, with no difference in mortality or readmission; no person-judged outcome was reported."
        falsifier: "Randomised trials of acute geriatric units finding no reduction in delirium, falls or functional decline at discharge, or a measure of self-rated quality of life showing no gain."
    - id: D01-settled-2
      claim: "Multicomponent non-drug delirium prevention probably reduces new delirium in hospitalised adults outside intensive care by about two fifths, from 18% to 11%, in medical and surgical wards alike; no trial measured frailty. It probably makes little or no difference to mortality."
      claim_type: effect
      confidence: moderate
      confidence_history:
        - date: "2026-11-21"
          confidence: moderate
          note: "Reworded to match its source: from \"cuts\" delirium to \"probably reduces\" it, in hospitalised adults outside intensive care, with little or no difference to mortality. Confidence unchanged."
      outcome: "Delirium"
      evidence: "Cochrane review of 22 trials; the delirium figure pools the 14 trials of multicomponent prevention, 3,693 adults, moderate certainty because no trial could be blinded; inpatient mortality from 10 trials, low certainty (Burton et al., 2021)"
      pmids: ["34826144"]
      vat:
        reaches: harm
        person: unmeasured
        cost: reduced
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "Multicomponent non-drug interventions reduced incident delirium (10.5% v 18.4%, RR 0.57, moderate certainty) with little or no effect on inpatient mortality and a stay perhaps 1.3 days shorter (low certainty); delirium severity and duration were uncertain and no person-judged outcome was reported."
        falsifier: "Further well-blinded trials finding no reduction in incident delirium, or a trial measuring the person's own experience of the admission finding no difference."
    - id: D01-settled-3
      claim: "Structured exercise from the first days of an acute stay, in people with a mean age of 87, reverses the loss of function that usual care produces. The authors saw no adverse effects of the exercise itself; new delirium and falls were commoner in the exercise group, though neither difference was statistically significant."
      claim_type: effect
      confidence: moderate
      confidence_history:
        - date: "2026-11-07"
          confidence: moderate
          note: "Reworded to match its source. It said the exercise had \"no adverse effects\"; it now adds that new delirium and falls were commoner in the exercise group, though neither difference was statistically significant. Confidence unchanged."
      outcome: "Function"
      evidence: "One randomised trial, single centre, 370 people (Martínez-Velilla et al., 2019)"
      pmids: ["30419096"]
      vat:
        reaches: function
        person: shown
        person_confidence: low
        cost: unchanged
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "The primary outcomes, Barthel index and SPPB at discharge, improved against usual care (Barthel +6.9, SPPB +2.2 points) and cognition improved. Self-rated health on the EQ-5D visual analogue scale rose 13.2 points against usual care (95% CI 8.2 to 18.2), a secondary outcome in the full text, graded low because patients rating it knew their group and the trial ran at one centre. New delirium was 14.6% with exercise against 8.3% with usual care (OR 1.9, 95% CI 0.9 to 4.0) and falls in hospital 4 of 146 against 0 of 139, neither statistically significant; median stay was 8 days in both groups, readmission at 3 months did not differ, and mortality at 3 months was 11.9% with exercise against 9.7% with usual care (P = .62). Patients were 75 or over, with a Barthel score of 60 or more, able to walk and to communicate."
        falsifier: "A trial of in-hospital exercise in very old patients finding no difference in Barthel or SPPB at discharge, or a fall in self-rated quality of life."
    - id: D01-settled-4
      claim: "After hip fracture, joint care by orthopaedic surgeons and geriatricians lowers in-hospital and one-year mortality and delirium."
      claim_type: effect
      confidence: moderate
      outcome: "Survival"
      evidence: "Two meta-analyses, 37 and 18 studies (Van Heghe et al., 2021; Grigoryan et al., 2014)"
      pmids: ["34591127", "23912859"]
      vat:
        reaches: harm
        person: unmeasured
        cost: reduced
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "Orthogeriatric care lowered in-hospital mortality (28%), one-year mortality (14%) and delirium (19%) and shortened stay by about 1.5 days with marked heterogeneity; the effect on function was inconsistent and no person-judged outcome was reported."
        falsifier: "Randomised trials of orthogeriatric co-management after hip fracture finding no reduction in delirium or mortality."
    - id: D01-settled-5
      claim: "For selected older people referred for admission, hospital at home is a safe alternative to a ward: no difference in mortality or readmission, about half the chance of living in residential care six months later, and probably lower cost."
      claim_type: effect
      confidence: moderate
      outcome: "Home"
      evidence: "Cochrane review, 20 trials (Edgar et al., 2024)"
      pmids: ["38438116"]
      vat:
        reaches: place
        person: not_shown
        person_confidence: moderate
        cost: reduced
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "For older people, hospital at home roughly halved living in residential care at six months (RR 0.53) with little or no difference in mortality or readmission and in self-reported health status (moderate certainty); the initial hospital stay was shorter (low certainty) though hospital-at-home care itself lasted 3 to 20.7 days; satisfaction may be higher and few studies reported effects on caregivers."
        falsifier: "Trials finding older people treated at home no less likely to move into residential care, or carers' own time or health measured and found worse."
    - id: D01-settled-6
      claim: "An individualised discharge plan slightly shortens the stay and reduces readmission. It does not change health status or mortality."
      claim_type: effect
      confidence: moderate
      outcome: "Process"
      evidence: "Cochrane review, 33 trials (Gonçalves-Bradley et al., 2022)"
      pmids: ["35199849"]
      vat:
        reaches: process
        person: not_shown
        person_confidence: low
        cost: reduced
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "An individualised discharge plan slightly shortened the initial stay (0.73 days) and reduced readmission (RR 0.89) at moderate certainty, with little or no difference in mortality, functional status or psychological health (low certainty); satisfaction might rise for patients and, in one trial, caregivers.; caregiver satisfaction alone is not read as an effect on carers."
        falsifier: "Trials of individualised discharge planning finding no reduction in length of stay or readmission, or a gain in self-reported health that the review missed."
  experience:
    - id: D01-experience-0
      claim: "Frail older people who wait in the emergency department for a bed describe physical and psychological distress, and feeling disregarded, defenceless and resigned. Older people attending describe needs for comfort, help, food and drink. Confidence in the nurses, and a trusting relationship with them, sustains hope."
      claim_type: experience
      confidence: moderate
      outcome: "Waiting"
      evidence: "Two small qualitative studies of frail patients boarding in the department, a study of frail patients' needs there, a study of people aged 75 or over after a visit, and a review of pre-2010 studies (Iozzo et al., 2025; Bjurbo et al., 2025; Venema et al., 2023; Cetin-Sahin et al., 2019; Hoon et al., 2012). No source found gives patients' own account of corridor care."
      pmids: ["40429551", "40898611", "36773515", "32821794", "27820308"]
    - id: D01-experience-1
      claim: "On acute wards, older people subordinate their needs to those of staff and other patients, holding back information and requests for help. They take technical care for granted and judge care mainly on how staff relate to them, including whether they are seen as a person."
      claim_type: experience
      confidence: moderate
      outcome: "Being seen"
      evidence: "Two meta-ethnographies, of 63 and 43 sources, from an overlapping team, so not fully independent; older people in general rather than frail people specifically (Bridges et al., 2019; Bridges et al., 2009). One consequence for measurement: people who hold back requests will under-report unmet need in complaints and satisfaction surveys."
      pmids: ["31862528", "19854441"]
    - id: D01-experience-2
      claim: "Most older inpatients think walking in hospital is appropriate, but few expect to and few have discussed it with a doctor. Symptoms, fear of falling, lines and drains, their own unwillingness, and a ward environment that discourages activity keep them in bed."
      claim_type: experience
      confidence: moderate
      outcome: "Moving"
      evidence: "A survey of attitudes to exercise in hospital, a review of 48 studies of barriers, and two small qualitative studies, in the United States, the Netherlands and Singapore; none specific to frailty (So and Pierluissi, 2012; Dijkstra et al., 2022; van Dijk-Huisman et al., 2022; Lim et al., 2020). Patients' own unwillingness is a real barrier, so lying in bed cannot be put down only to the ward."
      pmids: ["22429118", "35908056", "35399054", "32268947"]
    - id: D01-experience-3
      claim: "At discharge, what matters to older people is getting their life back at home. They experience leaving as negotiating for independence while professionals orient to their dependence, and poor preparation and information recur."
      claim_type: experience
      confidence: moderate
      outcome: "Going home"
      evidence: "A meta-synthesis of patients with multiple conditions, a study of transitional care, a qualitative study after emergency-department visits, a study of delayed transfers and a small Norwegian study (Shamim et al., 2025; Allen et al., 2016; Condon et al., 2024; Smith et al., 2022; Nilsen et al., 2021)."
      pmids: ["41017050", "27469975", "38448831", "36193616", "34117673"]
    - id: D01-experience-4
      claim: "Older people and their carers are less likely than clinicians to see goal-setting in geriatric assessment as shared, and decisions about escalating treatment appear led by clinicians. In one acute medical unit, patients felt monitored and observed rather than actively treated."
      claim_type: experience
      confidence: low
      outcome: "Shared decisions"
      evidence: "A review of 91 patients' and carers' accounts of inpatient assessment, a small qualitative study in one unit, and a review graded by its authors with GRADE-CERQual that notes patients' views are seldom studied (O'Shaughnessy et al., 2023; Darby et al., 2016; Warner et al., 2023). Thin patient data."
      pmids: ["38066435", "26801585", "37588625"]
    - id: D01-experience-5
      claim: "Family carers of older inpatients, mostly of people with dementia or delirium, want to be recognised, listened to, informed and supported. Poor communication feeds their worry, and some compensate or find information for themselves."
      claim_type: experience
      confidence: moderate
      outcome: "Carers"
      evidence: "A review graded with GRADE-CERQual (29 studies), a meta-synthesis on dementia, a rapid review its authors call weak, a scoping review and a qualitative study (Lee-Steere et al., 2024; Burgstaller et al., 2018; Mockford, 2015; Liebzeit et al., 2023; Mahmoud et al., 2024). Some samples include intensive care and younger adults."
      pmids: ["38284503", "28639361", "29355178", "37598425", "39578718"]
    - id: D01-experience-6
      claim: "Delirium is remembered as distressing, and anxiety, flashbacks and shame about behaviour can persist after discharge. Relatives want information, communication and a part in care. Clinical measures treat delirium as over once it resolves."
      claim_type: experience
      confidence: moderate
      outcome: "After delirium"
      evidence: "Reviews of patients' and relatives' experience (Kuusisto-Gussmann et al., 2021; Steffen et al., 2025; Bélanger and Ducharme, 2011; Meyer et al., 2023; Shrestha and Fick, 2020). Downgraded for relevance: many samples are from intensive care or mixed ages, not frail older people."
      pmids: ["33991125", "41122003", "21999421", "37722790", "32374518"]
    - id: D01-experience-7
      claim: "Asked what matters in acute care, older people with frailty in one study described autonomy (information, control, feeling secure) and function. Research measuring outcomes after emergency care mostly measures physical function; security and self-determination are rarely assessed."
      claim_type: experience
      confidence: low
      outcome: "What matters"
      evidence: "One interview study of 22 older people with frailty, and its follow-on outcome measure (van Oppen et al., 2022; 2024); other studies of what older emergency patients want rank symptom relief and a diagnosis first, or abilities and emotions (Chera et al., 2024; Griese et al., 2025); a review of outcome measures after emergency care, in which 84% of studies measured physical function (Gettel et al., 2024). No core outcome set for acute frailty care was found."
      pmids: ["35216550", "39414637", "39514495", "41251602", "38366698"]
  standards:
    - name: "FRAIL strategy"
      claim_type: system_state
      body: "NHS England"
      year: 2024
      status: "Strategy with a self-assessment tool"
      asks: "Clinical Frailty Scale, NEWS2 and the 4AT within 30 minutes of arrival for people aged 65 and over; a multidisciplinary acute frailty team at least 10 hours a day (ideally 12), seven days a week; comprehensive geriatric assessment for everyone scoring 6 or more on the frailty scale, a threshold agreed with the British Geriatrics Society; advance care planning support at 7 or more; no more than 8 hours in the frailty service; a discharge summary within 24 hours."
      measured: "Self-assessment only. A 2023/24 incentive payment (CQUIN) rewarded frailty identification in emergency departments."
      evidence: "Its core, geriatric assessment, is backed by trials. Its time limits are consensus; no study tests them."
    - name: "The Model Acute Pathway"
      claim_type: system_state
      body: "NHS England with the Royal College of Physicians, Society for Acute Medicine and British Geriatrics Society"
      year: 2026
      status: "Standards; trusts self-assess and report to their boards"
      asks: "Frailty Scale and 4AT within 30 minutes of arrival; for people scoring 5 or more, a senior decision-maker skilled in frailty within 1 hour of referral (before 10am if overnight) and a consultant-level frailty expert within 6 hours by day or 14 hours overnight."
      measured: "Nationally, only the share of patients discharged within 72 hours. Everything else is local."
      evidence: "Too recent to have been evaluated."
    - name: "Best practice guide for NHS frailty pathways"
      claim_type: system_state
      body: "NHS England"
      year: 2026
      status: "Guidance; its metrics are suggested, and in its own words 'not nationally mandated or collected'"
      asks: "At least 70 hours a week of acute frailty service; geriatric assessment started within 1 hour of admission for people scoring 5 or more; a further assessment at home within 24 to 48 hours of discharge; a full assessment bundle (4AT, medication review, falls assessment, personalised care plan)."
      measured: "Suggested only. The one outcome-like measure is the share of people whose frailty score is the same or lower six months later. It asks for patient-reported outcome and experience measures, and says national assurance metrics will come with the modern service framework for frailty and dementia."
      evidence: "No evaluation. Its case studies report large gains, none of them independently evaluated."
    - name: "Same-day acute frailty services"
      claim_type: system_state
      body: "NHS Improvement and NHS England"
      year: 2019
      status: "National ambition: every hospital with a major emergency department to run an acute frailty service at least 70 hours a week by December 2019"
      asks: "Geriatric assessment within 30 minutes of an ambulance arrival; screening for geriatric syndromes within 1 hour for people scoring 7 or more; a multidisciplinary team 10 hours a day, seven days a week; out-of-hours admissions seen by noon the next day."
      measured: "Local."
      evidence: "It cites a medication-review trial for cutting adverse drug reactions, which the trial supports (21% to 12%), and for shortening stays by three days, which that trial did not find: median stay was 8 days in both arms (O'Connor et al., 2016)."
      pmids: ["27365262"]
    - name: "Co-ordinated frailty care for better outcomes, and the SAMIT 75+ dashboard"
      claim_type: system_state
      body: "Getting It Right First Time (GIRFT)"
      year: 2025
      status: "Guidance and a national benchmarking dashboard"
      asks: "Frailty Scale as early as possible in any setting; a locally agreed threshold for geriatric assessment (commonly a score above 5 or 6); a single point of access seven days a week; the Frail-tED review of alternatives to the emergency department."
      measured: "SAMIT 75+, refreshed monthly, ranks hospitals on admission demand, early discharge, beds used by long stays, and readmission or repeat admission."
      evidence: "These are measures of demand and flow. None measures whether people are alive, at home or able to do what matters to them."
    - name: "Silver Book II"
      claim_type: system_state
      body: "British Geriatrics Society"
      year: 2021
      status: "Good practice guide for the first 72 hours of urgent care"
      asks: "Assessment as a continuing process, not a single event; unit-based geriatric services in preference to visiting liaison teams; a frailty champion on the acute medical unit."
      measured: "Not a measurement framework."
      evidence: "Its preference for units matches the trials of acute geriatric units. It says plainly that the evidence behind geriatric emergency care recommendations remains a challenge."
    - name: "Society for Acute Medicine Benchmarking Audit (SAMBA)"
      claim_type: system_state
      body: "Society for Acute Medicine"
      year: 2022
      status: "Annual one-day national audit"
      asks: "Benchmarks time to initial assessment (4 hours) and to consultant review."
      measured: "In 2022, 117 hospitals, 90% of those that answered, said they used a validated frailty tool, but only 45% of 3,604 patients aged 70 and over were assessed with one. Frail patients were less likely to be seen within 4 hours or reviewed by a consultant in time. Among the 2,142 patients with features of frailty, assessment by an acute frailty service went with more same-day discharge (odds ratio 1.55); the services may have seen the people more likely to go home."
      evidence: "A process audit. The gap it measures, between policy on paper and assessment at the bedside, is the finding."
      pmids: ["39014306", "38192597"]
    - name: "National Hip Fracture Database and Best Practice Tariff"
      claim_type: system_state
      body: "Royal College of Physicians"
      year: 2007
      status: "National audit since 2007; tariff paid for meeting care standards since 2010"
      asks: "Prompt surgery, orthogeriatric review, delirium and bone-health assessment, mobilisation by the day after surgery."
      measured: "Every hip fracture in England, Wales and Northern Ireland, with 30-day mortality."
      evidence: "The one English frailty-related indicator set tested against outcomes, and the tests disagree. Against Scotland, 30-day mortality fell by 1.7 points more after the tariff; comparing English hospitals paid the tariff with those not, surgery within 48 hours rose 5.9 points but the 0.6-point fall in mortality was not significant. More orthogeriatrician time went with lower mortality (3.4% relative, per 2.5 extra hours per patient)."
      pmids: ["31362544", "32052455", "27915229", "26172938"]
  abroad:
    - id: D01-abroad-0
      country: "Germany"
      claim_type: effect
      model: "Geriatricians integrated into hip-fracture care in certified orthogeriatric centres; a tariff for early geriatric rehabilitation in hospital; ISAR screening in emergency departments"
      finding: "In claims data from 121 certified centres, hospitals where the geriatrician worked on the surgical ward had a 28% lower 30-day death hazard than those with a low-frequency consult service, at similar cost. The signal is depth of involvement, not certification. ISAR predicts poorly (AUC 0.62–0.66) and, at the usual cut-off, flags 82% of attenders aged 75 and over. No controlled evaluation of early geriatric rehabilitation for medical patients was found."
      confidence: low
      pmids: ["42477569", "24969966"]
      vat:
        reaches: place
        person: unmeasured
        cost: unmeasured
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "In claims data from 121 certified German centres, hospitals with geriatricians integrated on the surgical ward had a 28% lower 30-day death hazard than low-frequency consult services, with similar costs; ISAR screening predicted adverse outcomes only modestly (AUC 0.62 to 0.66); no person-judged outcome was measured."
        falsifier: "Adjusted comparisons across German centres finding no difference in survival between integrated and low-frequency consult models."
    - id: D01-abroad-1
      country: "Japan"
      claim_type: effect
      model: "Universal long-term care insurance (2000); municipal community-based integrated care; the Kihon Checklist frailty screen; resident-run community salons"
      finding: "The Kihon Checklist predicts dependency well (frail HR 4.77), which is prediction rather than benefit. People who joined community salons or going-out programmes had about half the rate of new disability (HR about 0.49), in observational studies where people chose to take part. No verified study shows the insurance system itself improves function, hospital use or place of death."
      confidence: low
      pmids: ["28479274", "25888596", "38569560"]
      vat:
        reaches: function
        person: unmeasured
        cost: unmeasured
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "The Kihon Checklist predicted new long-term care certification (frail HR 4.77); in propensity-matched observational studies, salon participants and going-out programme participants had lower incidence of new disability (HR about 0.49); no person-judged outcome, hospital use or place of death was measured."
        falsifier: "A controlled evaluation of community salons or going-out programmes finding no difference in new disability once self-selection is accounted for."
    - id: D01-abroad-2
      country: "Denmark and the Nordic countries"
      claim_type: effect
      model: "Reablement required by law before home help (Denmark); preventive home visits for everyone at home aged 75 and over (Denmark); Senior Alert prevention register (Sweden)"
      finding: "Reablement is not shown to improve function or quality of life: the Cochrane review is very low certainty, and a 2025 Swedish trial and a 2026 meta-analysis of 27 trials found no clear effect. Preventive home visits work only in their stronger forms: more than nine visits cut nursing-home admission (RR 0.66), and a clinical examination improved function, while pooled across all trials there was no significant effect. Under Senior Alert, fewer than half of planned falls and nutrition interventions were carried out."
      confidence: very_low
      pmids: ["27726122", "40211212", "42380867", "11866651", "18375879", "34286078"]
      vat:
        reaches: place
        person: not_shown
        person_confidence: very_low
        cost: unchanged
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "Reablement showed at most a slight, very low certainty gain in function; a Swedish trial found no between-group difference in self-reported quality of life, EQ-5D or SPPB and no clear difference in homecare hours; home visits cut nursing-home admission only with more than nine visits (RR 0.66) and reduced functional decline only with multidimensional assessment or a clinical examination; under Senior Alert fewer than half of planned interventions were carried out."
        falsifier: "Adequately powered trials of reablement or intensive preventive home visits finding a gain in self-rated quality of life or function, or none in nursing-home admission even in the stronger forms."
    - id: D01-abroad-3
      country: "Norway"
      claim_type: effect
      model: "The 2012 Coordination Reform moved care to municipalities, with municipal acute beds and charges for delayed discharge"
      finding: "Municipal acute beds reduced hospital admissions in a nationwide natural experiment, most among people aged 80 and over. After the reform, fewer older people died in hospital (adjusted rate ratio 0.87), but the deaths moved to nursing homes: deaths at home did not change."
      confidence: low
      pmids: ["37151780", "33147248"]
      vat:
        reaches: process
        person: unmeasured
        cost: unmeasured
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "Municipal acute wards reduced acute hospital admissions, most among people aged 80 and over; after the reform fewer older people died in hospital (aRRR 0.87) and more in nursing homes, with no change in deaths at home, and the person's preferred place of death was not recorded."
        falsifier: "Admission rates showing no change with municipal acute wards, or a study recording preferred place of death finding the shift away from hospital ran against preferences."
  first_principles:
    - belief: "Earlier is better."
      parts:
        - claim: "Long waits for care in an acute episode harm older people."
          claim_type: exposure_harm
          confidence: low
          evidence: "Consistent, graded observational evidence across England and France; see what the setting itself does, above."
          pmids: ["35042695", "37930696", "40229528"]
        - claim: "Giving the same specialist input sooner than it is already given improves outcomes."
          claim_type: effect
          confidence: very_low
          evidence: "Where timing has been randomised, results lean to no gain: HIP ATTACK, ENABLE III, AVERT."
          pmids: ["32050090", "25800768", "25892679"]
          vat:
            reaches: place
            person: not_shown
            person_confidence: low
            cost: unchanged
            accompanied: unmeasured
            carers: unmeasured
            equity: unstratified
            note: "ENABLE III found no difference in patient-reported quality of life, symptom impact or mood with early rather than delayed palliative care but better one-year survival (63% v 48%) and similar hospital days; HIP ATTACK found no difference in deaths or major complications with surgery at a median 6 rather than 24 hours; AVERT found fewer favourable outcomes on the modified Rankin Scale with very early, higher-dose mobilisation."
            falsifier: "A randomised trial giving the same specialist input sooner rather than later in frail older people that finds a gain in self-rated quality of life, function or survival."
      verdict: "Intuition is right about delay and not shown about speed. The evidence fits a threshold: long waits harm, while bringing forward care that is already reasonably prompt has not helped in the trials that tested it. Avoiding long delays is the better-supported aim."
    - belief: "Hospital is bad for frail older people, and ten days in bed ages their muscles by ten years."
      parts:
        - claim: "Many older people leave hospital less able than they were."
          claim_type: natural_history
          confidence: moderate
          evidence: "About three in ten, rising steeply with age and frailty (Loyd et al., 2019; Covinsky et al., 2003)."
          pmids: ["31734122", "12657063"]
        - claim: "Bed rest causes loss of strength and fitness."
          claim_type: exposure_harm
          confidence: moderate
          evidence: "Experiment in healthy volunteers (Kortebein et al., 2008)."
          pmids: ["18948558"]
        - claim: "The hospital stay, rather than the illness that caused it, causes most of the loss."
          claim_type: exposure_harm
          confidence: low
          evidence: "Two thirds of the loss at discharge had begun before admission (Covinsky et al., 2003); immobility in hospital is strongly linked to decline but confounded by severity (Brown et al., 2004)."
          pmids: ["12657063", "15271112"]
        - claim: "Ten days in bed ages an older person's muscles by ten years."
          claim_type: exposure_harm
          confidence: very_low
          evidence: "No study read states a years-of-ageing equivalence; it appears to be an extrapolation from a 2007 research letter on bed rest and skeletal muscle in healthy older adults, whose figures could not be read at source because PubMed holds no abstract. The companion study found strength fell but everyday physical performance did not, and in acutely admitted patients grip strength and muscle mass did not fall significantly."
          pmids: ["17456818", "18948558", "28286250"]
      verdict: "The substance is right and well evidenced: many frail people leave hospital worse, and lying in bed weakens muscle. The slogan is not: it is an extrapolation, not a finding. The more exact and more useful point is that much decline starts before admission and much of what happens in hospital (immobility, delirium, bed rest without a reason) is modifiable."
    - belief: "Staying in hospital longer than necessary is worse for frail older patients."
      parts:
        - claim: "Excess stay waiting to leave causes harm."
          claim_type: exposure_harm
          confidence: very_low
          evidence: "Mostly low-quality studies; those delayed are frailer to begin with (Rojas-García et al., 2017)."
          pmids: ["28898930"]
        - claim: "What happens during the days in hospital (lying in bed, delirium) is linked to decline."
          claim_type: exposure_harm
          confidence: low
          evidence: "Mobility was the strongest process factor in decline and length of stay itself had a small direct effect (Zisberg et al., 2015; Brown et al., 2004; Witlox et al., 2010)."
          pmids: ["25597557", "15271112", "20664045"]
        - claim: "Getting people up and moving during an acute stay prevents the loss."
          claim_type: effect
          confidence: moderate
          evidence: "Randomised trial: structured exercise from the first days of the stay, mean age 87, reversed the loss of function seen with usual care (Martínez-Velilla et al., 2019)."
          pmids: ["30419096"]
          vat:
            reaches: function
            person: shown
            person_confidence: low
            cost: unchanged
            accompanied: unmeasured
            carers: unmeasured
            equity: unstratified
            note: "The primary outcomes, Barthel index and SPPB at discharge, improved against usual care (Barthel +6.9, SPPB +2.2 points) and cognition improved. Self-rated health on the EQ-5D visual analogue scale rose 13.2 points against usual care (95% CI 8.2 to 18.2), a secondary outcome in the full text, graded low because patients rating it knew their group and the trial ran at one centre. New delirium was 14.6% with exercise against 8.3% with usual care (OR 1.9, 95% CI 0.9 to 4.0) and falls in hospital 4 of 146 against 0 of 139, neither statistically significant; median stay was 8 days in both groups, readmission at 3 months did not differ, and mortality at 3 months was 11.9% with exercise against 9.7% with usual care (P = .62). Patients were 75 or over, with a Barthel score of 60 or more, able to walk and to communicate."
            falsifier: "A trial of in-hospital exercise in very old patients finding no difference in Barthel or SPPB at discharge, or a fall in self-rated quality of life."
      verdict: "Likely true, and unproven as a count of days. The evidence points less at the number of days than at how they are spent: immobility, imposed bed rest and delirium are where the harm is measurable, and getting people moving is the one part a trial has tested and found to work. A shorter stay spent in bed is not the same gain as a stay spent upright."
  open:
    - id: D01-open-0
      question: "Does assessment at the emergency-department front door add to what assessment on admission already does?"
      claim_type: effect
      confidence: low
      evidence: "Trials disagree. A Finnish trial of geriatric assessment in the emergency department found no difference in hospital days over a year; an Irish trial of an emergency-department therapy and social work team cut admissions and improved function at six months; a review of 15 studies found a small effect on function only (Alakare et al., 2021; Cassarino et al., 2021; Hughes et al., 2019)."
      pmids: ["34215193", "34319971", "30875098"]
      vat:
        reaches: function
        person: not_shown
        person_confidence: low
        cost: unchanged
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "A Finnish trial of geriatric assessment in the emergency department found no difference in cumulative hospital days or any secondary outcome; an Irish emergency-department therapy and social work team halved emergency-department hours (6.4 v 12.1), cut admissions and improved function at 30 days and six months; a review of 15 studies found a small effect on function and none on quality of life or hospitalisation."
        falsifier: "A trial adding front-door assessment to assessment on admission that finds no gain in function and no reduction in time spent in hospital."
    - id: D01-open-1
      question: "Does assessment before the crisis, at home or in the community, change what happens?"
      claim_type: effect
      confidence: low
      evidence: "Little or no effect on death or care-home admission; possibly fewer unplanned admissions; small gains in function in home-based programmes (Briggs et al., 2022; Hayes et al., 2025)."
      pmids: ["35521829", "39964054"]
      vat:
        reaches: person
        person: shown
        person_confidence: low
        cost: unmeasured
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "Community geriatric assessment made little or no difference to death or nursing-home admission and may have reduced unplanned admissions (low certainty); home-based programmes improved function (SMD 0.17) and health-related quality of life at 6 to 24 months, with fewer hospitalisations and lower mortality at 36 months.; whether fewer admissions meant fewer days in hospital for the person is not reported, so cost is unmeasured."
        falsifier: "Further trials of home-based geriatric assessment finding no difference in health-related quality of life or function."
    - id: D01-open-2
      question: "Is giving the same specialist input sooner better than giving it a little later?"
      claim_type: effect
      confidence: very_low
      evidence: "No frailty trial compares the timing of the same input. The hip-fracture evidence for 'early' assessment is mostly before-and-after studies with 'early' undefined, and a meta-analysis of five small trials of orthogeriatric care started before surgery found no significant effect (Mazarello Paes et al., 2025; Buecking et al., 2013). The one trial that does randomise timing is in advanced cancer: palliative care started early rather than three months later made no difference to quality of life, symptoms or mood, though one-year survival was better (ENABLE III; Bakitas et al., 2015). Where timing has been randomised outside frailty, the results lean to no gain: hip surgery at a median of six hours rather than 24 did not reduce deaths or complications (HIP ATTACK, 2020), and very early, higher-dose mobilisation after stroke made a good recovery less likely (AVERT, 2015). Very low means not shown, not wrong: avoiding long delays is better supported than racing to be first."
      pmids: ["40449538", "23667392", "25800768", "32050090", "25892679"]
      vat:
        reaches: place
        person: not_shown
        person_confidence: low
        cost: unchanged
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "ENABLE III found no difference in patient-reported quality of life, symptom impact or mood with early rather than delayed palliative care but better one-year survival (63% v 48%) and similar hospital days; HIP ATTACK found no difference in deaths or major complications with surgery at a median 6 rather than 24 hours; AVERT found fewer favourable outcomes on the modified Rankin Scale with very early, higher-dose mobilisation. Five small trials of preoperative orthogeriatric care showed no significant effect, and the hip-fracture associations with early assessment come mostly from before-and-after studies with timing ill-defined, so they are not read as a timing effect."
        falsifier: "A randomised trial giving the same specialist input sooner rather than later in frail older people that finds a gain in self-rated quality of life, function or survival."
sources:
  - authors: "Huss A, Stuck AE, Rubenstein LZ, et al."
    title: "Multidimensional preventive home visit programs for community-dwelling older adults: a systematic review and meta-analysis of randomized controlled trials"
    container: "Journals of Gerontology: Series A"
    year: 2008
    detail: "63(3):298-307"
    pmid: "18375879"
  - authors: "Buecking B, Timmesfeld N, Riem S, et al."
    title: "Early orthogeriatric treatment of trauma in the elderly: a systematic review and metaanalysis"
    container: "Deutsches Ärzteblatt International"
    year: 2013
    detail: "110(15):255-62"
    pmid: "23667392"
  - authors: "Grigoryan KV, Javedan H, Rudolph JL"
    title: "Orthogeriatric care models and outcomes in hip fracture patients: a systematic review and meta-analysis"
    container: "Journal of Orthopaedic Trauma"
    year: 2014
    detail: "28(3):e49-55"
    pmid: "23912859"
  - authors: "Singler K, Heppner HJ, Skutetzky A, et al."
    title: "Predictive validity of the identification of seniors at risk screening tool in a German emergency department setting"
    container: "Gerontology"
    year: 2014
    detail: "60(5):413-9"
    pmid: "24969966"
  - authors: "Hikichi H, Kondo N, Kondo K, et al."
    title: "Effect of a community intervention programme promoting social interactions on functional disability prevention for older adults: propensity score matching and instrumental variable analyses, JAGES Taketoyo study"
    container: "Journal of Epidemiology and Community Health"
    year: 2015
    detail: "69(9):905-10"
    pmid: "25888596"
  - authors: "Neuburger J, Currie C, Wakeman R, et al."
    title: "The impact of a national clinician-led audit initiative on care and mortality after hip fracture in England: an external evaluation using time trends in non-audit data"
    container: "Medical Care"
    year: 2015
    detail: "53(8):686-91"
    pmid: "26172938"
  - authors: "Satake S, Shimokata H, Senda K, et al."
    title: "Validity of Total Kihon Checklist Score for Predicting the Incidence of 3-Year Dependency and Mortality in a Community-Dwelling Older Population"
    container: "Journal of the American Medical Directors Association"
    year: 2017
    detail: "18(6):552.e1-552.e6"
    pmid: "28479274"
  - authors: "Gusdal AK, Johansson-Pajala RM, Arkkukangas M, et al."
    title: "Preventing Falls and Malnutrition among Older Adults in Municipal Residential Care in Sweden: A Registry Study"
    container: "SAGE Open Nursing"
    year: 2021
    detail: "7:23779608211026161"
    pmid: "34286078"
  - authors: "Hagen TP, Tjerbo T"
    title: "The Causal Effect of Community Hospitals on General Hospital Admissions. Evaluation of a Natural Experiment Using Register Data"
    container: "International Journal of Integrated Care"
    year: 2023
    detail: "23(2):10"
    pmid: "37151780"
  - authors: "Morikawa M, Harada K, Kurita S, et al."
    title: "Estimating the Effect of Engagement in Community-Based Going-Out Program on Incidence Disability in Older Adults"
    container: "Journal of the American Medical Directors Association"
    year: 2024
    detail: "25(6):104973"
    pmid: "38569560"
  - authors: "Hayes C, Yigezu A, Dillon S, et al."
    title: "Home-Based Comprehensive Geriatric Assessment for Community-Dwelling, At-Risk, Frail Older Adults: A Systematic Review and Meta-Analysis"
    container: "Journal of the American Geriatrics Society"
    year: 2025
    detail: "73(6):1929-1939"
    pmid: "39964054"
  - authors: "Gustafsson LK, Söderman M, Johansson C, et al."
    title: "Interprofessional homebased reablement intervention for older adults in Sweden: a randomized controlled trial"
    container: "BMC Geriatrics"
    year: 2025
    detail: "25(1):242"
    pmid: "40211212"
  - authors: "Mazarello Paes V, Ting A, Masters J, et al."
    title: "A systematic review of the association between early comprehensive geriatric assessment and outcomes in hip fracture care for older people"
    container: "The Bone & Joint Journal"
    year: 2025
    detail: "107-B(6):595-603"
    pmid: "40449538"
  - authors: "Högstedt K, Grooten WJA, Flink M, et al."
    title: "The components and effects of home rehabilitation on activities of daily living and physical performance of community dwelling older people with low physical performance - a systematic review and meta-analysis of randomized controlled trials"
    container: "BMC Geriatrics"
    year: 2026
    detail: "26(1)"
    pmid: "42380867"
  - authors: "Iozzo P, Cannizzaro G, Bambi S, et al."
    title: "The Experience of Frail Older Patients in the Boarding Area in the Emergency Department: A Qualitative Systematic Review"
    container: "Journal of Clinical Medicine"
    year: 2025
    detail: "14(10)"
    pmid: "40429551"
  - authors: "Bjurbo C, Eriksson U, Muntlin Å"
    title: "Frail Older Patients' Experiences During Boarding in the Emergency Department: A Qualitative Study"
    container: "Journal of Advanced Nursing"
    year: 2025
    detail: "82(5):5244-5255"
    pmid: "40898611"
  - authors: "Venema D, Vervoort SCJM, de Man-van Ginkel JM, et al."
    title: "What are the needs of frail older patients in the emergency department? A qualitative study"
    container: "International Emergency Nursing"
    year: 2023
    detail: "67:101263"
    pmid: "36773515"
  - authors: "Cetin-Sahin D, Ducharme F, McCusker J, et al."
    title: "Experiences of an Emergency Department Visit Among Older Adults and Their Families: Qualitative Findings From a Mixed-Methods Study"
    container: "Journal of Patient Experience"
    year: 2019
    detail: "7(3):346-356"
    pmid: "32821794"
  - authors: "Hoon LS, Mackey S, Hong-Gu H"
    title: "Elderly patients' experiences of care received in the emergency department: a systematic review"
    container: "JBI Library of Systematic Reviews"
    year: 2012
    detail: "10(23):1363-1409"
    pmid: "27820308"
  - authors: "Bridges J, Collins P, Flatley M, et al."
    title: "Older people's experiences in acute care settings: Systematic review and synthesis of qualitative studies"
    container: "International Journal of Nursing Studies"
    year: 2019
    detail: "102:103469"
    pmid: "31862528"
  - authors: "Bridges J, Flatley M, Meyer J"
    title: "Older people's and relatives' experiences in acute care settings: systematic review and synthesis of qualitative studies"
    container: "International Journal of Nursing Studies"
    year: 2009
    detail: "47(1):89-107"
    pmid: "19854441"
  - authors: "So C, Pierluissi E"
    title: "Attitudes and expectations regarding exercise in the hospital of hospitalized older adults: a qualitative study"
    container: "Journal of the American Geriatrics Society"
    year: 2012
    detail: "60(4):713-8"
    pmid: "22429118"
  - authors: "Dijkstra F, van der Sluis G, Jager-Wittenaar H, et al."
    title: "Facilitators and barriers to enhancing physical activity in older patients during acute hospital stay: a systematic review"
    container: "The International Journal of Behavioral Nutrition and Physical Activity"
    year: 2022
    detail: "19(1):99"
    pmid: "35908056"
  - authors: "van Dijk-Huisman HC, Raeven-Eijkenboom PH, Magdelijns FJH, et al."
    title: "Barriers and enablers to physical activity behaviour in older adults during hospital stay: a qualitative study guided by the theoretical domains framework"
    container: "BMC Geriatrics"
    year: 2022
    detail: "22(1):314"
    pmid: "35399054"
  - authors: "Lim SH, Ang SY, Ong HK, et al."
    title: "Promotion of mobility among hospitalised older adults: An exploratory study on perceptions of patients, carers and nurses"
    container: "Geriatric Nursing"
    year: 2020
    detail: "41(5):608-614"
    pmid: "32268947"
  - authors: "Shamim S, Bunkenborg G, Kollerup MG, et al."
    title: "Journeying Home: Elderly Patients' Experiences and Needs During Hospital Discharge- A Meta-Synthesis"
    container: "Scandinavian Journal of Caring Sciences"
    year: 2025
    detail: "39(3):e70113"
    pmid: "41017050"
  - authors: "Allen J, Hutchinson AM, Brown R, et al."
    title: "User Experience and Care Integration in Transitional Care for Older People From Hospital to Home: A Meta-Synthesis"
    container: "Qualitative Health Research"
    year: 2016
    detail: "27(1):24-36"
    pmid: "27469975"
  - authors: "Condon B, Griffin A, Fitzgerald C, et al."
    title: "Older adults experience of transition to the community from the emergency department: a qualitative evidence synthesis"
    container: "BMC Geriatrics"
    year: 2024
    detail: "24(1):233"
    pmid: "38448831"
  - authors: "Smith H, Grindey C, Hague I, et al."
    title: "Reducing delayed transfer of care in older people: A qualitative study of barriers and facilitators to shorter hospital stays"
    container: "Health Expectations"
    year: 2022
    detail: "25(6):2628-2644"
    pmid: "36193616"
  - authors: "Nilsen ER, Hollister B, Söderhamn U, et al."
    title: "What matters to older adults? Exploring person-centred care during and after transitions between hospital and home"
    container: "Journal of Clinical Nursing"
    year: 2021
    detail: "31(5-6):569-581"
    pmid: "34117673"
  - authors: "O'Shaughnessy Í, Fitzgerald C, Hayes C, et al."
    title: "Stakeholders' experiences of comprehensive geriatric assessment in an inpatient hospital setting: a qualitative systematic review and meta-ethnography"
    container: "BMC Geriatrics"
    year: 2023
    detail: "23(1):821"
    pmid: "38066435"
  - authors: "Darby J, Williamson T, Logan P, et al."
    title: "Comprehensive geriatric assessment on an acute medical unit: a qualitative study of older people's and informal carer's perspectives of the care and treatment received"
    container: "Clinical rehabilitation"
    year: 2016
    detail: "31(1):126-134"
    pmid: "26801585"
  - authors: "Warner BE, Lound A, Grailey K, et al."
    title: "Perspectives of healthcare professionals and older patients on shared decision-making for treatment escalation planning in the acute hospital setting: a systematic review and qualitative thematic synthesis"
    container: "EClinicalMedicine"
    year: 2023
    detail: "62:102144"
    pmid: "37588625"
  - authors: "Lee-Steere K, Mudge A, Liddle J, et al."
    title: "Understanding family carer experiences and perceptions of engagement in delirium prevention and care for adults in hospital: Qualitative systematic review"
    container: "Journal of Clinical Nursing"
    year: 2024
    detail: "33(4):1320-1345"
    pmid: "38284503"
  - authors: "Burgstaller M, Mayer H, Schiess C, et al."
    title: "Experiences and needs of relatives of people with dementia in acute hospitals-A meta-synthesis of qualitative studies"
    container: "Journal of Clinical Nursing"
    year: 2018
    detail: "27(3-4):502-515"
    pmid: "28639361"
  - authors: "Mockford C"
    title: "A review of family carers' experiences of hospital discharge for people with dementia, and the rationale for involving service users in health research"
    container: "Journal of Healthcare Leadership"
    year: 2015
    detail: "7:21-28"
    pmid: "29355178"
  - authors: "Liebzeit D, Jaboob S, Bjornson S, et al."
    title: "A scoping review of unpaid caregivers' experiences during older adults' hospital-to-home transitions"
    container: "Geriatric Nursing"
    year: 2023
    detail: "53:218-226"
    pmid: "37598425"
  - authors: "Mahmoud A, Raghuraman S, Richards E, et al."
    title: "Experience of carers for older people with delirium: a qualitative study"
    container: "Aging & Mental Health"
    year: 2024
    detail: "29(5):881-888"
    pmid: "39578718"
  - authors: "Kuusisto-Gussmann E, Höckelmann C, von der Lühe V, et al."
    title: "Patients' experiences of delirium: A systematic review and meta-summary of qualitative research"
    container: "Journal of Advanced Nursing"
    year: 2021
    detail: "77(9):3692-3706"
    pmid: "33991125"
  - authors: "Steffen J, Aggar C, Hutchinson C"
    title: "The Long-Term Impact of Delirium: An Integrative Review of Patient Experiences"
    container: "Australasian Journal on Ageing"
    year: 2025
    detail: "44(4):e70103"
    pmid: "41122003"
  - authors: "Bélanger L, Ducharme F"
    title: "Patients' and nurses' experiences of delirium: a review of qualitative studies"
    container: "Nursing in Critical Care"
    year: 2011
    detail: "16(6):303-15"
    pmid: "21999421"
  - authors: "Meyer G, Mauch M, Seeger Y, et al."
    title: "Experiences of relatives of patients with delirium due to an acute health event - A systematic review of qualitative studies"
    container: "Applied Nursing Research"
    year: 2023
    detail: "73:151722"
    pmid: "37722790"
  - authors: "Shrestha P, Fick DM"
    title: "Family caregiver's experience of caring for an older adult with delirium: A systematic review"
    container: "International Journal of Older People Nursing"
    year: 2020
    detail: "15(4):e12321"
    pmid: "32374518"
  - authors: "van Oppen JD, Coats TJ, Conroy SP, et al."
    title: "What matters most in acute care: an interview study with older people living with frailty"
    container: "BMC Geriatrics"
    year: 2022
    detail: "22(1):156"
    pmid: "35216550"
  - authors: "van Oppen JD, Conroy SP, Lalseta J, et al."
    title: "The patient-reported outcome measure for older people living with frailty receiving acute care (PROM-OPAC): field-testing and validation"
    container: "Journal of Patient-Reported Outcomes"
    year: 2024
    detail: "8(1):119"
    pmid: "39414637"
  - authors: "Griese JA, Ünlü L, van Oppen J, et al."
    title: "Assessing what matters most in older emergency department patients"
    container: "Age and Ageing"
    year: 2025
    detail: "54(11)"
    pmid: "41251602"
  - authors: "Chera T, Tinetti M, Travers J, et al."
    title: "\"What Matters\" in the Emergency Department: A Prospective Analysis of Older Adults' Concerns and Desired Outcomes"
    container: "Medical Care"
    year: 2024
    detail: "62(12 Suppl 1):S50-S56"
    pmid: "39514495"
  - authors: "Gettel CJ, Galske J, Sather AR, et al."
    title: "Patient-reported outcome measure use among older adults after emergency department care: A systematic review"
    container: "Academic Emergency Medicine"
    year: 2024
    detail: "31(3):273-287"
    pmid: "38366698"
  - authors: "Loyd C, Markland AD, Zhang Y, et al."
    title: "Prevalence of Hospital-Associated Disability in Older Adults: A Meta-analysis"
    container: "Journal of the American Medical Directors Association"
    year: 2019
    detail: "21(4):455-461.e5"
    pmid: "31734122"
  - authors: "Covinsky KE, Palmer RM, Fortinsky RH, et al."
    title: "Loss of independence in activities of daily living in older adults hospitalized with medical illnesses: increased vulnerability with age"
    container: "Journal of the American Geriatrics Society"
    year: 2003
    detail: "51(4):451-8"
    pmid: "12657063"
  - authors: "Boyd CM, Landefeld CS, Counsell SR, et al."
    title: "Recovery of activities of daily living in older adults after hospitalization for acute medical illness"
    container: "Journal of the American Geriatrics Society"
    year: 2008
    detail: "56(12):2171-9"
    pmid: "19093915"
  - authors: "Brown CJ, Redden DT, Flood KL, et al."
    title: "The underrecognized epidemic of low mobility during hospitalization of older adults"
    container: "Journal of the American Geriatrics Society"
    year: 2009
    detail: "57(9):1660-5"
    pmid: "19682121"
  - authors: "Kortebein P, Symons TB, Ferrando A, et al."
    title: "Functional impact of 10 days of bed rest in healthy older adults"
    container: "Journals of Gerontology: Series A"
    year: 2008
    detail: "63(10):1076-81"
    pmid: "18948558"
  - authors: "Brown CJ, Friedkin RJ, Inouye SK"
    title: "Prevalence and outcomes of low mobility in hospitalized older patients"
    container: "Journal of the American Geriatrics Society"
    year: 2004
    detail: "52(8):1263-70"
    pmid: "15271112"
  - authors: "Rojas-García A, Turner S, Pizzo E, et al."
    title: "Impact and experiences of delayed discharge: A mixed-studies systematic review"
    container: "Health Expectations"
    year: 2017
    detail: "21(1):41-56"
    pmid: "28898930"
  - authors: "Kamo T, Asahi R, Inaba Y, et al."
    title: "Impact of Frailty on Activities of Daily Living in Hospitalized Older Adults: A Systematic Review and Meta-Analysis"
    container: "Geriatrics & Gerontology International"
    year: 2026
    detail: "26(9):e70811"
    pmid: "42642794"
  - authors: "Gibb K, Seeley A, Quinn T, et al."
    title: "The consistent burden in published estimates of delirium occurrence in medical inpatients over four decades: a systematic review and meta-analysis study"
    container: "Age and Ageing"
    year: 2020
    detail: "49(3):352-360"
    pmid: "32239173"
  - authors: "Witlox J, Eurelings LS, de Jonghe JF, et al."
    title: "Delirium in elderly patients and the risk of postdischarge mortality, institutionalization, and dementia: a meta-analysis"
    container: "JAMA"
    year: 2010
    detail: "304(4):443-51"
    pmid: "20664045"
  - authors: "Van Ancum JM, Scheerman K, Jonkman NH, et al."
    title: "Change in muscle strength and muscle mass in older hospitalized patients: A systematic review and meta-analysis"
    container: "Experimental Gerontology"
    year: 2017
    detail: "92:34-41"
    pmid: "28286250"
  - authors: "Zisberg A, Shadmi E, Gur-Yaish N, et al."
    title: "Hospital-associated functional decline: the role of hospitalization processes beyond individual risk factors"
    container: "Journal of the American Geriatrics Society"
    year: 2015
    detail: "63(1):55-62"
    pmid: "25597557"
  - authors: "Gill TM, Allore HG, Gahbauer EA, et al."
    title: "Change in disability after hospitalization or restricted activity in older persons"
    container: "JAMA"
    year: 2010
    detail: "304(17):1919-28"
    pmid: "21045098"
  - authors: "Gilbert T, Neuburger J, Kraindler J, et al."
    title: "Development and validation of a Hospital Frailty Risk Score focusing on older people in acute care settings using electronic hospital records: an observational study"
    container: "Lancet"
    year: 2018
    detail: "391(10132):1775-1782"
    pmid: "29706364"
  - authors: "Pedersen MM, Bodilsen AC, Petersen J, et al."
    title: "Twenty-four-hour mobility during acute hospitalization in older medical patients"
    container: "Journals of Gerontology: Series A"
    year: 2012
    detail: "68(3):331-7"
    pmid: "22972940"
  - authors: "Bo M, Bonetto M, Bottignole G"
    title: "Length of Stay in the Emergency Department and Occurrence of Delirium in Older Medical Patients"
    container: "Journal of the American Geriatrics Society"
    year: 2016
    detail: "64(5):1114-9"
    pmid: "27160482"
  - authors: "Kortebein P, Ferrando A, Lombeida J, et al."
    title: "Effect of 10 days of bed rest on skeletal muscle in healthy older adults"
    container: "JAMA"
    year: 2007
    detail: "297(16):1772-4"
    pmid: "17456818"
  - authors: "Boyd CM, Ricks M, Fried LP"
    title: "Functional decline and recovery of activities of daily living in hospitalized, disabled older women: the Women's Health and Aging Study I"
    container: "Journal of the American Geriatrics Society"
    year: 2009
    detail: "57(10):1757-66"
    pmid: "19694869"
  - authors: "Jones S, Moulton C, Swift S, et al."
    title: "Association between delays to patient admission from the emergency department and all-cause 30-day mortality"
    container: "Emergency Medicine Journal"
    year: 2022
    detail: "39(3):168-173"
    pmid: "35042695"
  - authors: "Roussel M, Teissandier D, Yordanov Y, et al."
    title: "Overnight stay in the emergency department and mortality in older patients"
    container: "JAMA Internal Medicine"
    year: 2023
    detail: "183(12):1378-1385"
    pmid: "37930696"
  - authors: "Bannelier H, Zerah L, Catoire P, et al."
    title: "Association between time to geriatric ward admission and change in functional status in older adults after an emergency department visit: a prospective cohort study"
    container: "Internal and Emergency Medicine"
    year: 2025
    detail: "20(8):2551-2558"
    pmid: "40229528"
  - authors: "Lauque D, Khalemsky A, Boudi Z, et al."
    title: "Length-of-stay in the emergency department and in-hospital mortality: a systematic review and meta-analysis"
    container: "Journal of Clinical Medicine"
    year: 2022
    detail: "12(1):32"
    pmid: "36614835"
  - authors: "HIP ATTACK Investigators"
    title: "Accelerated surgery versus standard care in hip fracture (HIP ATTACK): an international, randomised, controlled trial"
    container: "Lancet"
    year: 2020
    detail: "395(10225):698-708"
    pmid: "32050090"
  - authors: "AVERT Trial Collaboration group"
    title: "Efficacy and safety of very early mobilisation within 24 h of stroke onset (AVERT): a randomised controlled trial"
    container: "Lancet"
    year: 2015
    detail: "386(9988):46-55"
    pmid: "25892679"
  - authors: "Ellis G, Gardner M, Tsiachristas A, et al."
    title: "Comprehensive geriatric assessment for older adults admitted to hospital"
    container: "Cochrane Database of Systematic Reviews"
    year: 2017
    detail: "9:CD006211"
    pmid: "28898390"
  - authors: "Baztán JJ, Suárez-García FM, López-Arrieta J, et al."
    title: "Effectiveness of acute geriatric units on functional decline, living at home, and case fatality among older patients admitted to hospital for acute medical disorders: meta-analysis"
    container: "BMJ (Clinical research ed.)"
    year: 2009
    detail: "338:b50"
    pmid: "19164393"
    doi: "10.1136/bmj.b50"
  - authors: "Fox MT, Persaud M, Maimets I, et al."
    title: "Effectiveness of acute geriatric unit care using acute care for elders components: a systematic review and meta-analysis"
    container: "Journal of the American Geriatrics Society"
    year: 2012
    detail: "60(12):2237-45"
    pmid: "23176020"
    doi: "10.1111/jgs.12028"
  - authors: "Burton JK, Craig L, Yong SQ, et al."
    title: "Non-pharmacological interventions for preventing delirium in hospitalised non-ICU patients"
    container: "Cochrane Database of Systematic Reviews"
    year: 2021
    detail: "11(11):CD013307"
    pmid: "34826144"
    doi: "10.1002/14651858.CD013307.pub3"
  - authors: "Martínez-Velilla N, Casas-Herrero A, Zambom-Ferraresi F, et al."
    title: "Effect of Exercise Intervention on Functional Decline in Very Elderly Patients During Acute Hospitalization: A Randomized Clinical Trial"
    container: "JAMA Internal Medicine"
    year: 2019
    detail: "179(1):28-36"
    pmid: "30419096"
    doi: "10.1001/jamainternmed.2018.4869"
  - authors: "O'Connor MN, O'Sullivan D, Gallagher PF, et al."
    title: "Prevention of Hospital-Acquired Adverse Drug Reactions in Older People Using Screening Tool of Older Persons' Prescriptions and Screening Tool to Alert to Right Treatment Criteria: A Cluster Randomized Controlled Trial"
    container: "Journal of the American Geriatrics Society"
    year: 2016
    detail: "64(8):1558-66"
    pmid: "27365262"
    doi: "10.1111/jgs.14312"
  - authors: "Van Heghe A, Mordant G, Dupont J, et al."
    title: "Effects of Orthogeriatric Care Models on Outcomes of Hip Fracture Patients: A Systematic Review and Meta-Analysis"
    container: "Calcified Tissue International"
    year: 2021
    detail: "110(2):162-184"
    pmid: "34591127"
    doi: "10.1007/s00223-021-00913-5"
  - authors: "Edgar K, Iliffe S, Doll HA, et al."
    title: "Admission avoidance hospital at home"
    container: "Cochrane Database of Systematic Reviews"
    year: 2024
    detail: "3(3):CD007491"
    pmid: "38438116"
    doi: "10.1002/14651858.CD007491.pub3"
  - authors: "Gonçalves-Bradley DC, Lannin NA, Clemson L, et al."
    title: "Discharge planning from hospital"
    container: "Cochrane Database of Systematic Reviews"
    year: 2022
    detail: "2(2):CD000313"
    pmid: "35199849"
    doi: "10.1002/14651858.CD000313.pub6"
  - authors: "Prescott M, Collinson M, Hall AJ, et al."
    title: "Home-based extended rehabilitation for older people with frailty (HERO): a multicentre randomised controlled trial"
    container: "Health Technology Assessment"
    year: 2026
    detail: "30(4):1–40"
    pmid: "41557460"
  - authors: "Arun B, Lewis SHM"
    title: "Frailty and deconditioning on the acute take"
    container: "Clinical Medicine (London)"
    year: 2026
    detail: "26(2):100548"
    pmid: "41500396"
  - authors: "Metcalfe D, Zogg CK, Judge A, et al."
    title: "Pay for performance and hip fracture outcomes: an interrupted time series and difference-in-differences analysis in England and Scotland"
    container: "The Bone & Joint Journal"
    year: 2019
    detail: "101-B(8):1015-1023"
    pmid: "31362544"
    doi: "10.1302/0301-620X.101B8.BJJ-2019-0173.R1"
  - authors: "O'Neill S, Kreif N, Sutton M, et al."
    title: "A comparison of methods for health policy evaluation with controlled pre-post designs"
    container: "Health Services Research"
    year: 2020
    detail: "55(2):328-338"
    pmid: "32052455"
    doi: "10.1111/1475-6773.13274"
  - authors: "Neuburger J, Currie C, Wakeman R, et al."
    title: "Increased orthogeriatrician involvement in hip fracture care and its impact on mortality in England"
    container: "Age and Ageing"
    year: 2017
    detail: "46(2):187-192"
    pmid: "27915229"
    doi: "10.1093/ageing/afw201"
  - authors: "Kamwa V, Knight T, Atkin C, et al."
    title: "Acute frailty services: results of a national day of care survey"
    container: "BMC Geriatrics"
    year: 2024
    detail: "24(1):608"
    pmid: "39014306"
    doi: "10.1186/s12877-024-05075-1"
  - authors: "Knight T, Atkin C, Kamwa V, et al."
    title: "The impact of frailty and geriatric syndromes on metrics of acute care performance: results of a national day of care survey"
    container: "EClinicalMedicine"
    year: 2023
    detail: "66:102278"
    pmid: "38192597"
    doi: "10.1016/j.eclinm.2023.102278"
  - authors: "Zhang Y, Green V, Montagu A"
    title: "Implementing an acute frailty service in the emergency department: a mixed-methods service evaluation of feasibility, patient outcomes and experience"
    container: "Journal of Evaluation in Clinical Practice"
    year: 2026
    detail: "32(3):e70432"
    pmid: "41911440"
  - authors: "Alakare J, Kemp K, Strandberg T, et al."
    title: "Systematic geriatric assessment for older patients with frailty in the emergency department: a randomised controlled trial"
    container: "BMC Geriatrics"
    year: 2021
    detail: "21(1):408"
    pmid: "34215193"
    doi: "10.1186/s12877-021-02351-2"
  - authors: "Cassarino M, Robinson K, Trépel D, et al."
    title: "Impact of assessment and intervention by a health and social care professional team in the emergency department on the quality, safety, and clinical effectiveness of care for older adults: A randomised controlled trial"
    container: "PLoS Medicine"
    year: 2021
    detail: "18(7):e1003711"
    pmid: "34319971"
    doi: "10.1371/journal.pmed.1003711"
  - authors: "Hughes JM, Freiermuth CE, Shepherd-Banigan M, et al."
    title: "Emergency Department Interventions for Older Adults: A Systematic Review"
    container: "Journal of the American Geriatrics Society"
    year: 2019
    detail: "67(7):1516-1525"
    pmid: "30875098"
    doi: "10.1111/jgs.15854"
  - authors: "Unseld T, Rapp K, König HH, et al."
    title: "Characterization of orthogeriatric care models and association with mortality and health-economic outcomes in patients with hip fractures: a retrospective cohort study from Germany"
    container: "BMC Geriatrics"
    year: 2026
    detail: "26(1)"
    pmid: "42477569"
    doi: "10.1186/s12877-026-08021-5"
  - authors: "Wallis M, Marsden E, Taylor A, et al."
    title: "The Geriatric Emergency Department Intervention model of care: a pragmatic trial"
    container: "BMC Geriatrics"
    year: 2018
    detail: "18(1):297"
    pmid: "30509204"
  - authors: "Briggs R, McDonough A, Ellis G, et al."
    title: "Comprehensive Geriatric Assessment for community-dwelling, high-risk, frail, older people"
    container: "Cochrane Database of Systematic Reviews"
    year: 2022
    detail: "5(5):CD012705"
    pmid: "35521829"
    doi: "10.1002/14651858.CD012705.pub2"
  - authors: "Cochrane A, Furlong M, McGilloway S, et al."
    title: "Time-limited home-care reablement services for maintaining and improving the functional independence of older adults"
    container: "Cochrane Database of Systematic Reviews"
    year: 2016
    detail: "10(10):CD010825"
    pmid: "27726122"
    doi: "10.1002/14651858.CD010825.pub2"
  - authors: "Stuck AE, Egger M, Hammer A, et al."
    title: "Home visits to prevent nursing home admission and functional decline in elderly people: systematic review and meta-regression analysis"
    container: "JAMA"
    year: 2002
    detail: "287(8):1022-8"
    pmid: "11866651"
    doi: "10.1001/jama.287.8.1022"
  - authors: "MacNeil Vroomen JL, Kjellstadli C, Allore HG, et al."
    title: "Reform influences location of death: Interrupted time-series analysis on older adults and persons with dementia"
    container: "PloS one"
    year: 2020
    detail: "15(11):e0241132"
    pmid: "33147248"
    doi: "10.1371/journal.pone.0241132"
  - authors: "Bakitas MA, Tosteson TD, Li Z, et al."
    title: "Early Versus Delayed Initiation of Concurrent Palliative Oncology Care: Patient Outcomes in the ENABLE III Randomized Controlled Trial"
    container: "Journal of Clinical Oncology"
    year: 2015
    detail: "33(13):1438-45"
    pmid: "25800768"
    doi: "10.1200/JCO.2014.58.6362"
  - authors: "NHS England"
    title: "FRAIL strategy: a strategy for the development and/or improvement of acute frailty same day emergency care services"
    container: "NHS England"
    year: 2024
    detail: "PRN00449"
    url: "https://www.england.nhs.uk/long-read/frail-strategy/"
  - authors: "NHS England, Royal College of Physicians, Society for Acute Medicine, British Geriatrics Society"
    title: "The Model Acute Pathway: standards for care of acutely unwell patients in their first 72 hours in hospital"
    container: "NHS England"
    year: 2026
    url: "https://www.england.nhs.uk/long-read/the-model-acute-pathway-standards-for-care-of-acutely-unwell-patients-in-their-first-72-hours-in-hospital/"
  - authors: "NHS England"
    title: "Best practice guide for NHS frailty pathways"
    container: "NHS England"
    year: 2026
    detail: "PRN02404"
  - authors: "Getting It Right First Time"
    title: "Co-ordinated frailty care for better outcomes: guidance for providing effective acute care to older people living with frailty"
    container: "GIRFT"
    year: 2025
    url: "https://gettingitrightfirsttime.co.uk/actions-to-help-provide-effective-acute-care-for-older-people-living-with-frailty/"
  - authors: "Buurman B, Martin F, Conroy S (section editors)"
    title: "Silver Book II: holistic assessment of older people"
    container: "British Geriatrics Society"
    year: 2021
    url: "https://www.bgs.org.uk/resources/silver-book-ii-holistic-assessment-of-older-people"
---

## The standing claim

Acute frailty is the domain where the evidence is strongest and the measurement weakest. What good care *consists of* is settled by trials: comprehensive geriatric assessment (CGA) for older people in hospital, care on a ward built for older people, active prevention of delirium, and getting people moving from the first day. Together these keep more older people alive and in their own homes, and they do it without changing mortality, which is the point: the gain is in where and how people live afterwards. What is *not* settled is the clock the NHS puts around that care. The 30-minute, 1-hour and 6-hour standards are professional consensus; no study tests them, and the one randomised trial of early against delayed specialist input that we found made no difference to quality of life. And the national measures count speed and flow, not whether people end up alive, at home and able to do what matters to them.

## What an admission does

Before asking what works, the baseline asks what happens anyway. About three in ten older people admitted acutely go home less able to wash, dress or get to the toilet than they were before they became ill, a rate that has not fallen as stays have shortened (Loyd et al., 2019). The risk climbs with age, from 23% at 70 to 74 to 63% at 90 and over (Covinsky et al., 2003), and with frailty. Older inpatients who can walk spend most of their stay lying down (Brown et al., 2009; Pedersen et al., 2012), and one in four has delirium (Gibb et al., 2020). These are frequency claims from cohorts, and under GRADE's rules for prognosis they start at high confidence and are graded **moderate**.

Two corrections keep the picture honest. First, much of the loss is already there on arrival: two thirds of the decline measured at discharge had begun in the illness before admission (Covinsky et al., 2003). Second, whether the stay itself *causes* the rest is harder to show than it looks, because sicker people stay longer, wait longer and move less. Bed rest weakens healthy older muscle in an experiment (Kortebein et al., 2008), and low mobility in hospital goes with sharply worse outcomes (Brown et al., 2004), but how far those links are cause rather than marker is graded **low**. The popular line that ten days in bed ages muscles by ten years traces to an extrapolation, not a finding. The useful point is the modifiable one: in one cohort, nearly 60% of bed-rest episodes among the least mobile patients had no recorded medical reason (Brown et al., 2004), and getting people up and moving is the part a trial has tested and found to work (Martínez-Velilla et al., 2019).

## What the evidence settles

**The outcome that matters can be moved, at high certainty.** A Cochrane review of 29 randomised trials and 13,766 people found that CGA for older people in hospital, on a geriatric ward or by a mobile team, makes it more likely they are alive and in their own home at 3 to 12 months (about 60 in 100 against 56 in 100; RR 1.06, 95% CI 1.01 to 1.10) and less likely they move into a care home (RR 0.80, 0.72 to 0.89), with no difference in mortality or dependence (Ellis et al., 2017). It may cost slightly more, on low-certainty evidence, so the case for it is the outcome, not a saving. Most of the trials of this outcome began assessment after the first 72 hours, so they show that assessment works, not that it must start at the front door.

**Where the care happens matters.** Two meta-analyses of acute geriatric units, which take patients in the acute phase rather than days later, agree. One found less functional decline at discharge (OR 0.82) and more people living at home afterwards (OR 1.30), with no change in deaths; it deliberately excluded units that took patients after three or more days in hospital (Baztán et al., 2009). The other, of 13 trials and 6,839 people with an average age of 81, found fewer falls (RR 0.51), less delirium (RR 0.73), less functional decline, more discharges home and lower costs (Fox et al., 2012). An earlier review suggested dedicated wards outperform visiting teams; the 2017 Cochrane update could not confirm it, because the comparison was underpowered (Ellis et al., 2011; 2017). The British Geriatrics Society's guide to urgent care recommends unit-based services over liaison services all the same, and on this evidence it is a reasonable reading (Silver Book II, 2021).

**The components each carry their own evidence.** Multicomponent, non-drug delirium prevention cuts new delirium from 18% to 11% (RR 0.57), on moderate-certainty evidence from 22 trials, though no effect on mortality has been shown (Burton et al., 2021). In a randomised trial of 370 people with a mean age of 87, twice-daily exercise from the first days of an acute stay reversed the loss of function that usual care produced, and self-rated health ended 13.2 points higher on a 100-point scale than with usual care, though patients rating it knew which group they were in. The authors saw no adverse effects of the exercise itself, though new delirium (14.6% against 8.3%) and falls (4 against none) were commoner in the exercise group, neither difference statistically significant (Martínez-Velilla et al., 2019). A medication review against the STOPP/START criteria cut in-hospital adverse drug reactions from 21% to 12% in a cluster-randomised trial of 732 older people, with lower drug costs and no change in length of stay (O'Connor et al., 2016). After hip fracture, joint care by orthopaedic surgeons and geriatricians lowers in-hospital and one-year mortality and delirium, on moderate-quality evidence from 37 studies (Van Heghe et al., 2021).

**Some of the best care keeps people out of the ward altogether.** For selected older people referred for admission, hospital at home makes little or no difference to mortality or readmission and about halves the chance of living in residential care six months later (RR 0.53), probably at lower cost (Edgar et al., 2024). A structured discharge plan shortens stays slightly and reduces readmission, but does not change health status (Gonçalves-Bradley et al., 2022).

**More is not automatically better.** Extended home exercise after discharge, in a 15-site trial, produced no benefit on physical quality of life and was not cost-effective (Prescott et al., 2026). Effective care has a shape, and adding volume beyond it does not help.

## What the NHS asks, and what it measures

England's national documents converge on one sequence, with small differences in where they set the thresholds. The NHS England FRAIL strategy (2024) asks for the Clinical Frailty Scale, NEWS2 and the 4AT delirium test within 30 minutes of arrival for everyone aged 65 and over, a multidisciplinary acute frailty team at least 10 hours a day seven days a week, CGA for everyone scoring 6 or more (a threshold agreed with the British Geriatrics Society), and no more than 8 hours in the frailty service. The Model Acute Pathway (2026, with the Royal College of Physicians, Society for Acute Medicine and British Geriatrics Society) adds a senior frailty decision-maker within 1 hour of referral and a consultant-level expert within 6 hours by day or 14 overnight for anyone scoring 5 or more. NHS England's best practice guide (May 2026) asks for at least 70 hours a week of acute frailty service, CGA started within an hour of admission, and a further assessment at home within 24 to 48 hours of discharge. GIRFT's 2025 guidance makes the same case and leaves the CGA threshold to local agreement.

The content of these standards is evidence-based: it is the CGA, unit-based care, delirium screening and early mobility the trials support. **The clocks are not.** No study tests whether assessment at 30 minutes, rather than 2 hours, or consultant review at 6 hours, rather than 12, changes what happens to patients. They are reasonable professional judgements about deconditioning, which can begin within hours of arrival as delirium, infection, new incontinence and falls (Arun & Lewis, 2026), but they are judgements.

**What is measured is flow.** GIRFT's SAMIT 75+ dashboard, refreshed monthly, ranks hospitals on admission demand, early discharge, beds used by long stays, and readmission. Nationally, the Model Acute Pathway will be reported through the share of patients discharged within 72 hours and the teams caring for them; everything else is local. NHS England's 2026 guide is candid: its frailty metrics are suggested, "not nationally mandated or collected", it asks for patient-reported outcome and experience measures, and it says national assurance metrics will come with the modern service framework for frailty and dementia. Its outcome-like measures are few: the share of people whose frailty score is the same or lower six months later, and the share of people living with frailty who live outside a care home. None follows a person from an acute admission to ask whether, months later, they are alive, at home and able to do what matters to them, which is the outcome the trials show care can move.

**Where an indicator has been tested against outcomes, the result is contested.** Hip fracture is the one area where England has measured a care standard for years and asked whether meeting it saves lives. Against Scotland as a control, 30-day mortality fell 1.7 percentage points more after the Best Practice Tariff (Metcalfe et al., 2019). Comparing English hospitals that were paid the tariff with those that were not, surgery within 48 hours rose 5.9 points but the 0.6-point fall in mortality was not significant, and the authors "cannot be confident that best practice tariffs were effective" (O'Neill et al., 2020). What does hold across designs is that more orthogeriatrician time goes with lower mortality (Neuburger et al., 2017). The lesson for frailty measurement is that a process target can be met without the outcome following.

## Where practice stands

**The gap between policy and the bedside is measured, and it is wide.** In the Society for Acute Medicine's 2022 national audit, 117 hospitals, 90% of those that answered, said they used a validated frailty tool, but only 45% of 3,604 patients aged 70 and over were assessed with one (Kamwa et al., 2024). Frail patients were less likely to be seen within 4 hours of arrival (moderate frailty, adjusted OR 0.67) or reviewed by a consultant within the recommended time (OR 0.55) than robust patients (Knight et al., 2023). The people the standards exist for are the people least likely to receive them on time.

**Acute frailty services exist, but their reach is selective.** Assessment by an acute frailty service went with more same-day discharge (adjusted OR 1.55), a process outcome from a cross-sectional design (Kamwa et al., 2024). A single-centre evaluation of an emergency-department frailty service found shorter stays and fewer admissions among those reviewed, but only 8.1% of 5,717 eligible presentations were reviewed, and they were chosen rather than allocated (Zhang et al., 2026). It shows what the model can do, not that it reliably does it.

**The front door itself is where the evidence is least certain.** Randomised trials of assessment in the emergency department disagree. A Finnish trial of systematic geriatric assessment for frail people aged 75 and over found no difference in hospital days or any other outcome over a year (Alakare et al., 2021). An Irish trial, in lower-urgency patients aged 65 and over, of an emergency-department team of a social worker, occupational therapist and physiotherapist cut emergency-department stay from 12.1 to 6.4 hours and admissions from 56% to 19%, and improved function at six months (Cassarino et al., 2021). A review of 15 emergency-department studies found a small effect on function and none on hospitalisation (Hughes et al., 2019).

## What good looks like, chosen on outcomes

We define "good" by the outcome the trials show can move, being alive and in one's own home, and choose exemplars on the evidence that they move it, not on reputation.

**The exemplar is the acute geriatric ward model, not a named hospital:** CGA for older people in hospital, delivered on a unit built for older people, with delirium prevention, early mobility and medication review as standard. That is what the Ellis, Baztán and Fox reviews test, and it is the only configuration in this domain with high-certainty evidence on the outcome that matters.

**Abroad, the strongest signal is depth of geriatric involvement.** In German claims data from 121 certified orthogeriatric centres, hospitals where the geriatrician worked on the surgical ward had a 28% lower 30-day death hazard than those with a low-frequency consult service, at similar cost (Unseld et al., 2026). Certification was common to all of them; what differed was how deeply geriatricians were involved. That is observational, but it points the same way as England's orthogeriatrician-hours finding.

**The best-quantified front-door model** is Australia's nurse-led GEDI service, evaluated in a pragmatic before-and-after trial at one hospital (n = 44,983 aged 70 and over): patients who arrived while the team was working were more likely to be discharged (HR 1.19) and spent less time in the emergency department, with no increase in mortality; re-presentation within 28 days leaned higher without reaching significance (HR 1.21, 0.99 to 1.49) (Wallis et al., 2018). One site and no randomisation are the limit on how far that travels.

**Upstream models are weaker than their reputations.** Several systems fund frailty care before the crisis in ways the NHS does not, and their outcome evidence is now assessed rather than assumed. A Cochrane review of community CGA for frail older people found little or no effect on death or care-home admission and, on low-certainty evidence, possibly fewer unplanned admissions (Briggs et al., 2022). Denmark's legal requirement to offer reablement before home help runs ahead of its evidence: the Cochrane review of reablement is very low certainty (Cochrane et al., 2016). Preventive home visits help only in their stronger forms: more than nine visits went with fewer nursing-home admissions (RR 0.66) (Stuck et al., 2002). After Norway's 2012 reform, fewer older people died in hospital, but the deaths moved to nursing homes, not home (MacNeil Vroomen et al., 2020). None of this says upstream care is wrong; it says that keeping people out of hospital and keeping them well at home are different outcomes, and only the second is the one that matters.

## Earlier: the open question

The claim that *earlier* specialist input changes trajectories is made more often in this domain than in any other, and it is the claim the evidence supports least. Every effective in-hospital intervention above starts at the beginning of the acute episode, so the trials show that care from the outset beats no specialist care. None compares the same care given earlier and later. The one trial that randomises timing, in advanced cancer, found that starting palliative care early rather than three months later made no difference to quality of life, symptoms or mood, though one-year survival was better (Bakitas et al., 2015). In the emergency department, the trials disagree. Where timing has been randomised elsewhere, the results lean to no gain: hip surgery at a median of six hours rather than 24 did not reduce deaths (HIP ATTACK, 2020), and very early, higher-dose mobilisation after stroke made a good recovery less likely (AVERT, 2015).

Two claims hide inside "earlier", and they should be held apart. That **long delays harm** is better supported: across England's emergency departments, deaths within 30 days rose with every hour's wait from five hours to twelve (Jones et al., 2022); older people who spent a night on an emergency-department trolley died in hospital more often (Roussel et al., 2023); and in one geriatric unit, death or loss of function at six months rose with each quarter of time to reach the ward (Bannelier et al., 2025). These are observational, and sicker patients wait longer, but the gradient is consistent: **low** certainty, at the upper end. That **moving the same input sooner helps** is **very low**. The evidence fits a threshold: long waits harm, while speeding up care that is already reasonably prompt adds little. Very low means not shown, not wrong; the common-sense case for "earlier" is mostly the case against long delay, and that part holds.

## Through the lenses

The measure here is **use value**: what the encounter does to the person. CGA keeps more people alive and in their own home, which is what older people most consistently say they want, and this domain can show it at high certainty. Whether the time at home was better as they would judge it has not been measured, and that is the gap. The national measures are, by contrast, almost entirely **exchange value**: time to assessment, discharge within 72 hours, bed days, readmission. They are not wrong to count those things; the system has to flow. But a hospital can climb SAMIT 75+ by discharging faster without anyone checking whether the people discharged are better off three months later, and the hip-fracture tariff shows a process target can be met while the outcome stays put. The domain's sharpest question is therefore not "how fast?" but "fast towards what?"

{{< vat-profile "domain" "D01" >}}

## Confidence and limits

The grades differ and are held apart deliberately. CGA in hospital: **high** certainty for being alive and at home, from international trials. Acute geriatric units, delirium prevention, early mobility, orthogeriatric care and hospital at home: **moderate**. The national time standards: **consensus**, untested. That long delays harm: **low**, at the upper end, from consistent observational gradients. That giving the same input sooner is better: **very low**, with the randomised tests of timing leaning to no gain. Front-door assessment: **low**, with conflicting trials. Upstream international models: **low to very low** on outcomes.

Most of the trial evidence is from high-income systems and much of it is more than a decade old. None of it reports results for people living in areas of high deprivation or in dispersed rural populations, so its transfer to those populations is assumed, not shown; that is the translation gap this publication exists to work on. The national documents were read from published copies; NICE's quality standards were not re-read at source in this revision and are not relied on here.

## What we are watching

Whether the modern service framework for frailty and dementia sets national measures that include an outcome a patient would recognise, not only flow; any trial that compares earlier with later geriatric assessment; NHS randomised evidence on emergency-department CGA; and whether the gap between frailty policy and frailty assessment at the bedside, 90% of hospitals against 45% of patients, closes in the next national audit.
