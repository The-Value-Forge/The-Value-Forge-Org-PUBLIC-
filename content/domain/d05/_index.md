---
title: OPAT
domain_code: D05
description: Oral treatment is non-inferior to intravenous for complex bone and joint infection and, at lower certainty, beyond it; home treatment has not been shown less safe than hospital but has never been compared by trial; nothing has been studied in frail older people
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
    note: Rewritten on the D05 foundations. The UK good practice recommendations are described from their full text, NICE NG15 from its recommendations; NHS England's 2025 guidance is no longer characterised, because it could not be read. Endocarditis oral switch is graded low, on the Cochrane review's rating; BALANCE is added for bloodstream infection; the registry's 92.4% is no longer used as comparative evidence; and the claim that the UK is the exemplar is withdrawn in favour of the oral-first model, since no cross-country outcome data exist
    url: "/assessments/d05-v2/"
  - version: 1
    assessed: '2026-06-18'
    note: Re-assessed under the pattern grading criteria v0.3. The ceftriaxone meta-analysis pooled twelve retrospective cohorts and found no statistically significant difference, which is not non-inferiority; it is now graded low, and a 2026 meta-analysis showing a 30-day mortality signal is added. Two NHS England service figures that could not be verified at source are restated qualitatively, and an unsourced 'most widely adopted internationally' is removed. OVIVA verified
    url: "/assessments/d05-v1/"
foundations:
  built: "2026-10-21"
  record: "https://github.com/The-Value-Forge/tvf-pipeline-spike/blob/main/docs/audits/d05-foundations-2026-10.md"
  titles:
    natural_history: "What happens to people treated with intravenous antibiotics outside hospital"
    setting_harms: "What lines, antibiotics and the hospital bed themselves do, and how sure we are it is the cause"
  reading: "Outpatient intravenous antibiotic therapy treats skin, bone, lung and urinary infections at home, and in the UK registry nine in ten courses end with the infection cured or improved, with line complications at about one or two per thousand treatment days. In one UK centre about one in ten patients went back into hospital within a month, more often if older, sicker or with an infection of the heart or blood vessels. Against completing the same treatment in hospital, outpatient therapy had a similar rate of adverse events, more readmissions, less C. difficile, fewer deaths and 40% lower cost, in matched observational data that cannot fully separate who was sent home. The bigger lever is upstream: oral antibiotics are non-inferior to intravenous ones for bone and joint infection (high certainty), and trials extend that to stable endocarditis and low-risk Staphylococcus aureus bloodstream infection at lower certainty, with far fewer line complications; seven days of treatment is non-inferior to fourteen for bloodstream infection. Every antibiotic day carries harm, and longer intravenous lines carry more complications than shorter ones. Stewardship programmes cut antibiotic use without raising deaths. The UK standards are consensus, built on mostly observational evidence, and the registry that measures outcomes is voluntary; on frail older people specifically, the 2026 recommendations found no data at all."
  natural_history:
    - id: D05-natural_history-0
      claim: "In UK outpatient antibiotic services, nine in ten courses end with the infection cured or improved; skin and soft-tissue infection is the commonest reason, and the average adult course is about 17 days."
      claim_type: natural_history
      confidence: moderate
      outcome: "Infection outcome"
      evidence: "BSAC National Outcomes Registry 2015–2019, 57 organisations, 27,841 episodes and 442,280 treatment days: infection cured or improved 92.4%, OPAT success or partial success 90.7%; skin and soft tissue 27.6%, bronchiectasis 11.4%, urinary 7.6%, diabetic foot 5.5%; mean adult duration 16.7 days (Gilchrist et al., 2022). Voluntary submission, so services that report may differ from those that do not."
      pmids: ["35187565"]
    - id: D05-natural_history-1
      claim: "In one UK teaching hospital, about one in ten people on outpatient intravenous antibiotics was admitted unplanned within 30 days, the commonest reason (42%) being that the infection worsened or did not respond; and the risk rises with age, comorbidity, recent admissions and infection of the heart or blood vessels."
      claim_type: natural_history
      confidence: moderate
      outcome: "Unplanned readmission"
      evidence: "1,073 patients in one UK teaching hospital: 30-day unplanned hospitalisation 11%; worsening or non-response 42% of these; age aOR 1.18 per decade, Charlson score aOR 1.11, prior admissions aOR 1.30 each, concurrent IV antimicrobials aOR 1.89, endovascular infection aOR 3.51; c-statistic 0.72, internally validated only (Durojaiye et al., 2018). Moderate for the 11% frequency in this centre; low for the predictors and for generalising beyond it."
      pmids: ["30502491"]
    - id: D05-natural_history-2
      claim: "Drug-resistant bacterial infection is a leading cause of death worldwide: in 2019, 1.27 million deaths were attributable to resistance and 4.95 million associated with it."
      claim_type: natural_history
      confidence: low
      outcome: "Deaths from resistance"
      evidence: "Modelled estimates for 204 countries from 471 million records; meticillin-resistant S. aureus alone caused more than 100,000 attributable deaths (Murray et al., 2022). Modelling with wide uncertainty intervals and thin data in low-income settings. Context for why every antibiotic day matters, not a finding about the OPAT population."
      pmids: ["35065702"]
  setting_harms:
    - id: D05-setting_harms-0
      claim: "In one US academic centre, one in five adult general-medicine inpatients given antibiotics had an adverse drug event associated with them within 30 days."
      claim_type: natural_history
      confidence: moderate
      outcome: "Adverse drug events"
      evidence: "1,488 adult inpatients on general medicine services receiving at least 24 hours of antibiotics, adjudicated by two infectious diseases clinicians: 20% had at least one antibiotic-associated adverse event in 30 days, mostly gastrointestinal, renal and haematological; a fifth of regimens that were not clinically indicated were associated with one, including seven C. difficile infections (Tamma et al., 2017). One centre, retrospective record review."
      pmids: ["28604925"]
    - id: D05-setting_harms-1
      claim: "The risk of an adverse event rises with every extra ten days of antibiotics."
      claim_type: exposure_harm
      confidence: low
      outcome: "Adverse drug events"
      evidence: "Same cohort: each additional 10 days of therapy conferred a 3% increased risk of an adverse event (Tamma et al., 2017); the abstract does not say whether relative or absolute. Longer courses go to sicker patients, so confounding by severity is likely; graded low."
      pmids: ["28604925"]
    - id: D05-setting_harms-2
      claim: "Peripherally inserted central catheters carry more than twice the risk of deep vein thrombosis of other central lines, and in outpatient antibiotic therapy specifically, shorter midline catheters had fewer major complications than PICCs."
      claim_type: exposure_harm
      confidence: low
      outcome: "Venous thrombosis, major line complications"
      evidence: "64 studies, 29,503 patients: in the 11 studies comparing PICCs with other central lines, DVT OR 2.55 (1.54 to 4.23), number needed to harm 26; in single-arm studies, PICC thrombosis was most frequent in the critically ill (13.9%) and people with cancer (6.7%) (Chopra et al., 2013), populations largely unlike outpatient therapy. In 2,824 OPAT patients across 69 Michigan hospitals, major device complications occurred with 0.8% of midline catheters against 3.4% of PICCs (adjusted HR 0.46, 0.23 to 0.91), most clearly for courses of 14 days or fewer (Paje et al., 2025). Observational; low."
      pmids: ["23697825", "39527077"]
    - id: D05-setting_harms-3
      claim: "An intravenous line for a long antibiotic course causes complications that an oral course does not: about one in eleven with a line, against one in a hundred with oral therapy."
      claim_type: exposure_harm
      confidence: high
      outcome: "Catheter complications"
      evidence: "OVIVA, randomised, 1,054 participants: IV catheter complications 9.4% against 1.0% with oral therapy (Li et al., 2019; Scarborough et al., 2019). In UK outpatient services, vascular-device complications ran at a median 1.4 per 1,000 treatment days (Gilchrist et al., 2022)."
      pmids: ["30699315", "31373271", "35187565"]
  settled:
    - id: D05-settled-0
      claim: "For complex bone and joint infection, oral antibiotics for the first six weeks are non-inferior to intravenous ones, with far fewer line complications and a saving of about £2,740 per patient."
      claim_type: effect
      confidence: high
      outcome: "Treatment failure at one year"
      evidence: "OVIVA, 26 NHS hospitals, 1,054 participants: treatment failure 13.2% oral against 14.6% IV, difference −1.4 points (90% CI −4.9 to 2.2), within the 7.5-point margin; serious adverse events no different; open-label with blinded adjudication; adults within seven days of surgery or starting treatment; one year of follow-up, so late recurrence cannot be excluded (Li et al., 2019; Scarborough et al., 2019). A 2025 meta-analysis of nine trials, 1,723 patients, found treatment failure no different (RR 0.96, 0.78 to 1.17), but with fracture-related infection excluded, recurrence favoured intravenous treatment (RR 1.47, 1.08 to 2.02), a slight tendency the authors flag (Lima et al., 2025)."
      pmids: ["30699315", "31373271", "40280255"]
      vat:
        reaches: harm
        person: not_shown
        person_confidence: moderate
        cost: reduced
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "OVIVA found treatment failure at one year non-inferior with oral therapy and catheter complications of 1.0% against 9.4% with intravenous; quality-adjusted life years, from quality-of-life data, did not differ, and the intravenous group stayed in hospital longer (Scarborough et al., 2019); the 2025 meta-analysis found treatment failure and adverse events no different."
        falsifier: "A trial with longer follow-up finding more treatment failure or late recurrence with oral therapy beyond the non-inferiority margin, or finding worse self-reported quality of life with oral treatment."
    - id: D05-settled-1
      claim: "In stable left-sided endocarditis, switching to oral antibiotics after at least ten days of intravenous treatment was non-inferior to continuing intravenous treatment in one trial."
      claim_type: effect
      confidence: low
      outcome: "Death, surgery, embolism, relapse"
      evidence: "POET, Denmark, 400 adults with streptococcal, E. faecalis, S. aureus or coagulase-negative staphylococcal endocarditis: composite outcome 9.0% oral against 12.1% IV, difference 3.1 points (−3.4 to 9.6), non-inferior (Iversen et al., 2018). The Cochrane review of endocarditis regimens, which includes POET, rates its evidence low or very low for high risk of bias (Martí-Carvajal et al., 2020); on the same evidence the more cautious grade stands: low. One open-label trial in selected stable patients."
      pmids: ["30152252", "32407558"]
      vat:
        reaches: none
        person: unmeasured
        cost: unmeasured
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "POET found the composite of death, unplanned cardiac surgery, embolism and relapse no worse with oral switch (9.0% against 12.1%); the Cochrane review states that no trial assessed quality of life, and neither abstract reports time in hospital."
        falsifier: "A second randomised trial in stable left-sided endocarditis finding more death, surgery, embolism or relapse with oral switch beyond the non-inferiority margin."
    - id: D05-settled-2
      claim: "In low-risk Staphylococcus aureus bloodstream infection, switching to oral antibiotics after five to seven days is non-inferior to continuing intravenous therapy, though serious adverse events were numerically more common with oral switch."
      claim_type: effect
      confidence: low
      outcome: "Complications at 90 days"
      evidence: "SABATO, 31 hospitals in four European countries, stopped for slow recruitment, without knowledge of outcomes, after 215 of a planned 430 were randomised (213 analysed); the non-inferiority margin of 10 points was set when the sample size was cut: primary endpoint 13% oral against 12% IV, difference 0.7 points (−7.8 to 9.1), within a 10-point margin; serious adverse events 34% against 26% (p = 0.29); 5,063 screened to find 213 eligible (Kaasch et al., 2024). Graded low for imprecision (the upper bound of 9.1 sits near the widened margin) and indirectness."
      pmids: ["38244557"]
      vat:
        reaches: none
        person: unmeasured
        cost: unmeasured
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "SABATO found 90-day complications no worse with oral switch (13% against 12%), with serious adverse events numerically higher (34% against 26%, not significant); no person-judged outcome or time in hospital is reported in the abstract."
        falsifier: "A fully powered trial in low-risk S. aureus bloodstream infection finding complications or serious adverse events significantly more common with early oral switch."
    - id: D05-settled-3
      claim: "For common infections in hospital (pneumonia, urinary and intra-abdominal infection), shorter antibiotic courses show no significant difference in effectiveness from longer ones; for bloodstream infection, seven days is non-inferior to fourteen."
      claim_type: effect
      confidence: moderate
      outcome: "Clinical cure, mortality, recurrence"
      evidence: "19 randomised trials, 2,867 patients, nine of them pilots: across the 13 studies and 1,727 patients evaluating it, no significant difference in clinical efficacy (risk difference 1.6%, −1.0% to 4.2%); risk differences for short-term mortality 0.3% and recurrence 2.1%, neither significant (Royer et al., 2018). BALANCE, 3,608 hospitalised patients with bloodstream infection in 74 hospitals in seven countries, 55% in intensive care: 90-day death 14.5% with seven days against 16.1% with fourteen, non-inferior (BALANCE Investigators, 2024). Moderate overall; high for bloodstream infection on BALANCE."
      pmids: ["29370318", "39565030"]
      vat:
        reaches: none
        person: unmeasured
        cost: unmeasured
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "Shorter courses showed no significant difference in clinical efficacy, microbiological cure, mortality or recurrence across 19 trials, and seven days was non-inferior to fourteen for 90-day death in BALANCE; neither abstract reports a person-judged outcome or time in hospital as an outcome."
        falsifier: "A trial finding higher mortality, recurrence or clinical failure with the shorter course, or worse self-reported recovery, beyond the non-inferiority margin."
    - id: D05-settled-4
      claim: "Hospital antibiotic stewardship increases treatment according to policy and shortens courses by about two days without increasing deaths."
      claim_type: effect
      confidence: high
      outcome: "Antibiotic use, mortality"
      evidence: "Cochrane, 221 studies: policy-compliant treatment 43% to 58% (high certainty); duration −1.95 days (high); mortality 11% in both arms (moderate); length of stay −1.12 days (moderate); effects on C. difficile and resistance very low certainty; searches to 2015, and indirect to outpatient therapy (Davey et al., 2017)."
      pmids: ["28178770"]
      vat:
        reaches: process
        person: unmeasured
        cost: reduced
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "Stewardship raised policy-compliant treatment from 43% to 58% and shortened antibiotic courses by 1.95 days, with mortality 11% in both arms and length of stay probably 1.12 days shorter; no person-judged outcome is reported."
        falsifier: "Trials of hospital stewardship finding higher mortality, treatment failure or worse patient-reported recovery in the intervention arm."
  experience:
    - id: D05-experience-0
      claim: "People treated with intravenous antibiotics at home value the freedom of being out of hospital and want to feel safe: a named lead, joined-up teams, clear information, a say in decisions, and staff who take time to reassure them."
      claim_type: experience
      confidence: moderate
      outcome: "Patient-centred care"
      evidence: "Focus groups with 16 adult patients and two interviews with carers from three Dutch hospitals, framed by the Picker principles: freedom and safety as the two central dimensions (Berrevoets et al., 2018). 28 interviews and a focus group in four NHS trusts in Northern England: outcomes good, but experience shaped by personal and material circumstances; looking after oneself harder than expected; car parking, late services and waiting in for the nurse frustrate; anxiety eased by staff taking time to reassure and give tailored information (Twiddy et al., 2018). In 17 patients treated for S. aureus bacteraemia, most preferred oral antibiotics for convenience, mobility and independence, while believing intravenous ones more effective (Walls et al., 2026)."
      pmids: ["30420352", "29326190", "40988120"]
    - id: D05-experience-1
      claim: "Managing an intravenous line at home asks a lot of patients and carers: learning the skills, handling supplies, infusing, protecting the line in daily life, troubleshooting failures and monitoring themselves."
      claim_type: experience
      confidence: low
      outcome: "Self-management burden"
      evidence: "Researcher-derived task analysis from 40 interviews and 20 observations in the United States (Keller et al., 2019). In a German pilot region, 58 patients surveyed were generally satisfied; in interviews many were initially unsure they could self-administer and were reassured by providers (Peter et al., 2024)."
      pmids: ["31161769", "38685017"]
    - id: D05-experience-2
      claim: "Self-administered home intravenous therapy is acceptable to patients and carers."
      claim_type: experience
      confidence: low
      outcome: "Acceptability"
      evidence: "Scoping review of 44 studies: the 14 on patient-centred outcomes found it a suitable alternative (Maaskant et al., 2025). A scoping review does not appraise or grade."
      pmids: ["40354030"]
    - id: D05-experience-3
      claim: "Self-administered therapy has outcomes broadly comparable to nurse- or clinic-delivered therapy, with failure more likely in older people, those with more comorbidity and those with central lines."
      claim_type: effect
      confidence: low
      outcome: "Treatment failure, complications"
      evidence: "Eleven comparisons were broadly comparable, two with more adverse events (Maaskant et al., 2025). In 1,064 episodes at one UK teaching hospital, 2023 to 2026, self-administered treatment failed in 9.1%, not significantly different from nurse-at-home (aRR 0.72) or clinic (aRR 0.94); vascular-access events possibly higher; within self-administration, older age, comorbidity, diabetes, peripheral vascular disease and central venous access were associated with failure (Durojaiye et al., 2026). Observational, with selection into self-administration."
      pmids: ["40354030", "42796749"]
      vat:
        reaches: none
        person: unmeasured
        cost: unmeasured
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "Treatment failure did not differ between self-administered, nurse-at-home and clinic therapy (9.1% failed with self-administration; aRR 0.72 and 0.94), with vascular-access events possibly higher; no person-judged outcome or time burden was reported, and the data are observational."
        falsifier: "A comparison measuring quality of life or the work of self-administration finding self-administered therapy worse for the person than nurse-delivered therapy."
  standards:
    - name: "UK good practice recommendations for OPAT"
      claim_type: system_state
      body: "British Society for Antimicrobial Chemotherapy and partners"
      year: 2026
      status: "Consensus recommendations with quality indicators; the 2012 adult set updated a 1998 consensus statement, a paediatric set followed in 2015, and combined updates in 2019 and 2026"
      asks: "Read in full text (open access). Service design, care delivery, outcome monitoring and quality assurance, with quality indicators for any setting. Oral therapy should always be used in preference to intravenous therapy where efficacy is equivalent (3.1). Because most of the literature reviewed was observational or case series, no levels of evidence are given. On older people, nurse-administered daily OPAT may mitigate concerns, and collaborative care with frailty services may improve outcomes, 'although no data on this were identified'."
      measured: "Voluntarily, through the BSAC National Outcomes Registry: 57 organisations submitted 2015–2019 (Gilchrist et al., 2022)."
      evidence: "Built from literature review and consensus, not tested as a service standard (Chapman et al., 2012; Noble et al., 2026)."
      sources: ["https://pmc.ncbi.nlm.nih.gov/articles/PMC13100498/"]
      pmids: ["22298347", "42028542", "35187565"]
    - name: "IDSA clinical practice guideline for OPAT"
      claim_type: system_state
      body: "Infectious Diseases Society of America"
      year: 2018
      status: "Guideline"
      asks: "Covers patient selection, infusion catheters, monitoring and stewardship; it does not recommend treatment for specific infections (Norris et al., 2019, abstract)."
      measured: "Not applicable in the NHS."
      evidence: "An expert-panel guideline."
      pmids: ["30423035"]
    - name: "National intravenous-to-oral switch criteria"
      claim_type: system_state
      body: "UK multidisciplinary Delphi panel"
      year: 2023
      status: "Expert consensus criteria and a decision aid for hospitalised adults"
      asks: "24 criteria for a timely switch from intravenous to oral antimicrobials in hospitalised adults, agreed at the fourth step of a Delphi (48 survey respondents and 33 workshop participants), after a third round with 242 respondents across the four UK nations."
      measured: "No national measure of switch rates was found."
      evidence: "The authors state clinical validation is still required (Harvey et al., 2023). The trials above show switching is safe in the infections tested."
      pmids: ["36983089"]
    - name: "Antimicrobial stewardship (NG15)"
      claim_type: system_state
      body: "NICE"
      year: 2015
      status: "Guideline, published 18 August 2015"
      asks: "Read at source. Consider reviewing intravenous antimicrobial prescriptions at 48 to 72 hours in all health and care settings, including community and outpatient services, using response to treatment and microbiology, to decide whether to continue and whether to switch to oral (1.1.39). Worded 'consider', the weaker form of NICE recommendation."
      measured: "No national measure of review or switch at 48 to 72 hours was found."
      evidence: "Stewardship interventions of this kind are well evidenced in hospital (Davey et al., 2017), and the switch it prompts is supported by the oral-switch trials above."
      sources: ["https://www.nice.org.uk/guidance/ng15/chapter/Recommendations"]
    - name: "NHS England guidance to integrated care boards on OPAT"
      claim_type: system_state
      body: "NHS England"
      year: 2025
      status: "Commissioning guidance"
      asks: "Not read at source: england.nhs.uk returned an empty page to every client in this session."
      measured: "Not established."
      evidence: "Nothing is stated about its content here."
      sources: ["https://www.england.nhs.uk/"]
  abroad:
    - id: D05-abroad-0
      country: "British Columbia, Canada"
      claim_type: effect
      model: "Population-wide outpatient intravenous therapy after a hospital stay for bacterial infection, matched against finishing the same course in hospital"
      finding: "In 1,842 matched patients, 2012 to 2018, over 90 days, adverse events were similar (35.6% against 39.0%, aOR 1.04), readmission higher (30.5% against 23.0%), C. difficile lower (1.2% against 3.1%), deaths lower (2.0% against 8.8%) and costs 40% lower (saving about $17,600 a patient). Observational, so sicker patients probably stayed in hospital, which may explain much of the mortality difference. A comparison within one system, not of one system against another."
      confidence: low
      pmids: ["35439822"]
      vat:
        reaches: harm
        person: unmeasured
        cost: unmeasured
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "In matched observational data over 90 days, outpatient therapy had similar overall adverse events, less C. difficile diarrhoea (1.2% against 3.1%), fewer deaths (2.0% against 8.8%), more readmission (30.5% against 23.0%) and lower direct healthcare costs; no person-judged outcome or count of days in hospital is reported."
        falsifier: "A comparison controlling for illness severity finding more adverse events, infection-related harm or deaths with outpatient completion than with inpatient completion."
    - id: D05-abroad-1
      country: "Denmark and continental Europe"
      claim_type: effect
      model: "Trials that moved treatment from intravenous to oral earlier than standard practice"
      finding: "POET in Denmark (endocarditis) and SABATO in Germany, France, the Netherlands and Spain (low-risk S. aureus bloodstream infection) both found oral switch non-inferior, extending the UK's OVIVA result beyond bone and joint infection. These are trials run in other countries, not evidence that any system does better than the NHS."
      confidence: low
      pmids: ["30152252", "38244557"]
      vat:
        reaches: none
        person: unmeasured
        cost: unmeasured
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "POET and SABATO each found their composite of death, complications or relapse no worse with oral switch, with serious adverse events numerically higher with oral switch in SABATO; neither reports a person-judged outcome."
        falsifier: "Further trials in these infections finding more death, complications or relapse with oral switch beyond the non-inferiority margin."
    - id: D05-abroad-2
      country: "Australia"
      claim_type: effect
      model: "One hospital-in-the-home service treating uncomplicated diverticulitis without admission"
      finding: "In a single-centre, unblinded trial of 118 patients, oral and intravenous antibiotics given at home showed no significant difference in 30-day unplanned admission (McClintock et al., 2023)."
      confidence: low
      pmids: ["37962086"]
      vat:
        reaches: none
        person: unmeasured
        cost: unmeasured
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "In 118 patients treated at home, oral and intravenous antibiotics showed no significant difference in 30-day unplanned admission, inflammatory markers, time to pain resolution, return to normal function, nutrition or bowel function."
        falsifier: "A trial finding more unplanned admission, slower pain resolution or slower return to normal function with oral antibiotics at home."
  first_principles:
    - belief: "Intravenous antibiotics are stronger than oral ones, so serious infections need a drip."
      parts:
        - claim: "Oral antibiotics are as effective as intravenous ones for serious infection."
          claim_type: effect
          confidence: moderate
          evidence: "Non-inferior in complex bone and joint infection (Li et al., 2019; high), stable endocarditis after initial IV treatment (Iversen et al., 2018; low), low-risk S. aureus bacteraemia (Kaasch et al., 2024; low). In a pragmatic trial in five rural US hospitals of patients needing two weeks or more of intravenous antibiotics, stopped early at two thirds of enrolment for a safety benefit, early oral transition had fewer adverse events (3.2% against 6.5%) with equivalent efficacy (Juskowich et al., 2026). Graded per infection, in selected patients; 'serious infection' in general is not tested."
          pmids: ["30699315", "30152252", "38244557", "41419216"]
          vat:
            reaches: harm
            person: unmeasured
            cost: unmeasured
            accompanied: unmeasured
            carers: unmeasured
            equity: unstratified
            note: "Oral treatment was non-inferior for treatment failure or composite complications in bone and joint infection, stable endocarditis and low-risk S. aureus bacteraemia, with fewer catheter complications in OVIVA and fewer adverse events (3.2% against 6.5%) in the COPAT trial; no person-judged outcome is reported in these abstracts."
            falsifier: "A trial in a serious infection finding more treatment failure, relapse or death with oral treatment beyond the non-inferiority margin."
        - claim: "The line itself is harmless."
          claim_type: exposure_harm
          confidence: high
          evidence: "Catheter complications 9.4% against 1.0% with oral therapy, randomised (Li et al., 2019; high); PICC thrombosis OR 2.55 against other central lines (Chopra et al., 2013; low); midlines fewer major complications than PICCs in OPAT (Paje et al., 2025; low)."
          pmids: ["30699315", "23697825", "39527077"]
      verdict: "Wrong for the infections that have been tested. Once a patient is stable and the drug is absorbed, the route matters less than the drug and the dose, and the drip brings harms of its own. The caveat is real: these trials selected stable patients, and endocarditis and S. aureus still need specialist judgement on who qualifies."
    - belief: "Hospital is the safest place to finish an intravenous course."
      parts:
        - claim: "Finishing intravenous treatment at home is as safe as finishing it in hospital."
          claim_type: effect
          confidence: very_low
          evidence: "Similar overall adverse events, more readmission, less C. difficile and fewer deaths with outpatient therapy, in matched observational data (Staples et al., 2022). In endocarditis, five comparative observational studies found lower mortality with OPAT (RR 0.40) but with I² 87% and no difference in readmission (Alkuwaiti et al., 2026). Between home-based and facility-based OPAT, no significant difference in readmission or failure (Hasegawa et al., 2023). No randomised trial of outpatient against inpatient completion was found; the UK registry's 92.4% has no comparator and is not evidence on this question."
          pmids: ["35439822", "42661246", "38028929"]
          vat:
            reaches: harm
            person: unmeasured
            cost: unmeasured
            accompanied: unmeasured
            carers: unmeasured
            equity: unstratified
            note: "Observational comparisons found similar overall adverse events with less C. difficile and fewer deaths but more readmission (British Columbia), lower mortality and acute kidney failure with no difference in readmission in endocarditis, and no difference in readmission or failure between home- and facility-based outpatient therapy; no person-judged outcome is reported."
            falsifier: "A randomised or severity-controlled comparison finding more adverse events, readmission or deaths when intravenous treatment is finished at home."
      verdict: "The observational evidence points the other way from the intuition, and the obvious bias (sicker people stay in) means it cannot settle the question. What can be said is that a well-run outpatient service has not been shown to be less safe, and readmission is the risk to manage."
    - belief: "A longer course of antibiotics is the safer course."
      parts:
        - claim: "Longer courses prevent relapse and death."
          claim_type: effect
          confidence: high
          evidence: "Not supported: no significant difference in efficacy, mortality or recurrence across trials of shorter against longer courses (Royer et al., 2018); for bloodstream infection, seven days was non-inferior to fourteen for 90-day death in 3,608 patients (BALANCE Investigators, 2024). High for bloodstream infection; moderate for the other infections."
          pmids: ["29370318", "39565030"]
          vat:
            reaches: none
            person: unmeasured
            cost: unmeasured
            accompanied: unmeasured
            carers: unmeasured
            equity: unstratified
            note: "Across trials of shorter against longer courses there was no significant difference in efficacy, mortality or recurrence, and seven days was non-inferior to fourteen for 90-day death in bloodstream infection; no person-judged outcome is reported."
            falsifier: "A trial finding significantly less relapse or death with the longer course."
        - claim: "Extra days of antibiotics cost nothing."
          claim_type: exposure_harm
          confidence: low
          evidence: "Each additional 10 days goes with a 3% higher adverse-event risk, in one observational cohort where longer courses go to sicker patients (Tamma et al., 2017)."
          pmids: ["28604925"]
      verdict: "For common infections, the extra days buy no cure and carry harm. Stewardship that shortens courses does not raise deaths (Davey et al., 2017)."
    - belief: "A once-daily drug that suits home treatment is as good as the standard one."
      parts:
        - claim: "Ceftriaxone is as effective as standard therapy for MSSA bloodstream infection."
          claim_type: effect
          confidence: very_low
          evidence: "Twelve retrospective cohorts: no significant difference, wide intervals, with the authors excluding bloodstream infection from endocarditis from their conclusion (Alsowaida et al., 2022). Eleven studies, 2,568 patients: 30-day mortality OR 3.33 (2.17 to 5.10), not significant at 90 days (OR 1.71, 0.75 to 3.90) (Maraolo et al., 2026). No randomised trial was found; the two reviews probably share cohorts."
          pmids: ["35326838", "42112603"]
          vat:
            reaches: none
            person: unmeasured
            cost: unmeasured
            accompanied: unmeasured
            carers: unmeasured
            equity: unstratified
            note: "One review of twelve retrospective cohorts found no significant difference in cure, mortality, readmission or adverse drug reactions; the other, of eleven studies, found 30-day mortality higher with ceftriaxone (OR 3.33), not significant at 90 days; no person-judged outcome or treatment burden is reported."
            falsifier: "A randomised trial finding higher mortality or more treatment failure with ceftriaxone than with standard therapy for MSSA bloodstream infection."
      verdict: "Convenience is not equivalence. The newer synthesis carries a short-term mortality signal, no randomised trial exists, and only one can settle it. Until then, ceftriaxone for this infection is not a default."
  open:
    - id: D05-open-0
      question: "Is finishing intravenous treatment at home as safe as in hospital for frail older people specifically?"
      claim_type: effect
      confidence: very_low
      evidence: "Age and comorbidity predict readmission (Durojaiye et al., 2018), adverse events in self-administration (Maaskant et al., 2025) and self-administration failure (Durojaiye et al., 2026); no trial in frail older people was found, and the 2026 UK recommendations identified no data on collaborative care with frailty services (Noble et al., 2026)."
      pmids: ["30502491", "40354030", "42796749", "42028542"]
      vat:
        reaches: none
        person: unmeasured
        cost: unmeasured
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "The sources are a risk model in which age and comorbidity predict 30-day unplanned hospitalisation, a scoping review and a cohort in which older age and comorbidity go with adverse events or failure in self-administration, and good practice recommendations that found no data on care with frailty services; no comparison of home with hospital in frail older people was found."
        falsifier: "A comparative study in frail older people finding more treatment failure, readmission, harm or worse self-reported wellbeing when intravenous treatment is finished at home than in hospital."
    - id: D05-open-1
      question: "Does oral switch extend safely to other serious infections and to higher-risk S. aureus bacteraemia?"
      claim_type: effect
      confidence: low
      evidence: "Tested so far in bone and joint infection, stable left-sided endocarditis, low-risk S. aureus bacteraemia (1 in 24 screened was eligible) and uncomplicated diverticulitis (Li et al., 2019; Iversen et al., 2018; Kaasch et al., 2024; McClintock et al., 2023), and across infections needing two weeks or more of treatment in one US rural system (Juskowich et al., 2026). In Gram-negative bloodstream infection, 13 studies, mostly observational: lower mortality with oral step-down overall, not significant in propensity-adjusted data (Onorato et al., 2026)."
      pmids: ["30699315", "30152252", "38244557", "37962086", "41419216", "42593719"]
      vat:
        reaches: harm
        person: unmeasured
        cost: unmeasured
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "Oral switch was non-inferior in each infection tested, with fewer catheter complications in OVIVA and a lower adverse-event rate (3.2% against 6.5%) in the COPAT trial; in Gram-negative bloodstream infection lower mortality with oral step-down was not significant in propensity-adjusted data; no source reports a person-judged outcome."
        falsifier: "A randomised trial in higher-risk S. aureus bacteraemia or another serious infection finding more treatment failure, relapse or death with oral switch beyond the non-inferiority margin."
    - id: D05-open-2
      question: "Do the national switch criteria change practice and outcomes?"
      claim_type: effect
      confidence: very_low
      evidence: "Consensus criteria await clinical validation (Harvey et al., 2023)."
      pmids: ["36983089"]
      vat:
        reaches: none
        person: unmeasured
        cost: unmeasured
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "A Delphi process reached consensus on 24 switch criteria and a decision aid; no outcome of using them was measured, and the authors state clinical validation is required."
        falsifier: "A study of the criteria in use finding no change in timely switch, or worse patient outcomes where they are applied."
sources:
  - authors: "Gilchrist M, Barr D, Drummond F, et al."
    title: "Outpatient parenteral antimicrobial therapy (OPAT) in the UK: findings from the BSAC National Outcomes Registry (2015-19)"
    container: "Journal of Antimicrobial Chemotherapy"
    year: 2022
    detail: "77(5):1481-1490"
    pmid: "35187565"
    doi: "10.1093/jac/dkac047"
  - authors: "Durojaiye OC, Kritsotakis EI, Johnston P, et al."
    title: "Developing a risk prediction model for 30-day unplanned hospitalization in patients receiving outpatient parenteral antimicrobial therapy"
    container: "Clinical Microbiology and Infection : the Official Publication of the European Society of Clinical Microbiology and Infectious Diseases"
    year: 2018
    detail: "25(7):905.e1-905.e7"
    pmid: "30502491"
    doi: "10.1016/j.cmi.2018.11.009"
  - authors: "Li HK, Rombach I, Zambellas R, et al."
    title: "Oral versus Intravenous Antibiotics for Bone and Joint Infection"
    container: "New England Journal of Medicine"
    year: 2019
    detail: "380(5):425-436"
    pmid: "30699315"
    doi: "10.1056/NEJMoa1710926"
  - authors: "Chopra V, Anand S, Hickner A, et al."
    title: "Risk of venous thromboembolism associated with peripherally inserted central catheters: a systematic review and meta-analysis"
    container: "Lancet"
    year: 2013
    detail: "382(9889):311-25"
    pmid: "23697825"
    doi: "10.1016/S0140-6736(13)60592-9"
  - authors: "Paje D, Walzl E, Heath M, et al."
    title: "Midline vs Peripherally Inserted Central Catheter for Outpatient Parenteral Antimicrobial Therapy"
    container: "JAMA Internal Medicine"
    year: 2025
    detail: "185(1):83-91"
    pmid: "39527077"
    doi: "10.1001/jamainternmed.2024.5984"
  - authors: "Tamma PD, Avdic E, Li DX, et al."
    title: "Association of Adverse Events With Antibiotic Use in Hospitalized Patients"
    container: "JAMA Internal Medicine"
    year: 2017
    detail: "177(9):1308-1315"
    pmid: "28604925"
    doi: "10.1001/jamainternmed.2017.1938"
  - authors: "Scarborough M, Li HK, Rombach I, et al."
    title: "Oral versus intravenous antibiotics for bone and joint infections: the OVIVA non-inferiority RCT"
    container: "Health Technology Assessment"
    year: 2019
    detail: "23(38):1-92"
    pmid: "31373271"
    doi: "10.3310/hta23380"
  - authors: "Lima JPC, Chagas KA, Oliveira LBP, et al."
    title: "Oral versus intravenous antibiotics for bone and joint infections: Systematic review and meta-analysis of randomized controlled trials"
    container: "Bone"
    year: 2025
    detail: "196:117494"
    pmid: "40280255"
    doi: "10.1016/j.bone.2025.117494"
  - authors: "Iversen K, Ihlemann N, Gill SU, et al."
    title: "Partial Oral versus Intravenous Antibiotic Treatment of Endocarditis"
    container: "New England Journal of Medicine"
    year: 2018
    detail: "380(5):415-424"
    pmid: "30152252"
    doi: "10.1056/NEJMoa1808312"
  - authors: "Martí-Carvajal AJ, Dayer M, Conterno LO, et al."
    title: "A comparison of different antibiotic regimens for the treatment of infective endocarditis"
    container: "Cochrane Database of Systematic Reviews"
    year: 2020
    detail: "5(5):CD009880"
    pmid: "32407558"
    doi: "10.1002/14651858.CD009880.pub3"
  - authors: "Kaasch AJ, López-Cortés LE, Rodríguez-Baño J, et al."
    title: "Efficacy and safety of an early oral switch in low-risk Staphylococcus aureus bloodstream infection (SABATO): an international, open-label, parallel-group, randomised, controlled, non-inferiority trial"
    container: "Lancet. Infectious Diseases"
    year: 2024
    detail: "24(5):523-534"
    pmid: "38244557"
    doi: "10.1016/S1473-3099(23)00756-9"
  - authors: "BALANCE Investigators; Daneman N, Rishu A, Pinto R, et al."
    title: "Antibiotic Treatment for 7 versus 14 Days in Patients with Bloodstream Infections"
    container: "New England Journal of Medicine"
    year: 2024
    detail: "392(11):1065-1078"
    pmid: "39565030"
    doi: "10.1056/NEJMoa2404991"
  - authors: "Royer S, DeMerle KM, Dickson RP, et al."
    title: "Shorter Versus Longer Courses of Antibiotics for Infection in Hospitalized Patients: A Systematic Review and Meta-Analysis"
    container: "Journal of Hospital Medicine"
    year: 2018
    detail: "13(5):336-342"
    pmid: "29370318"
    doi: "10.12788/jhm.2905"
  - authors: "Davey P, Marwick CA, Scott CL, et al."
    title: "Interventions to improve antibiotic prescribing practices for hospital inpatients"
    container: "Cochrane Database of Systematic Reviews"
    year: 2017
    detail: "2(2):CD003543"
    pmid: "28178770"
    doi: "10.1002/14651858.CD003543.pub4"
  - authors: "Berrevoets MAH, Oerlemans AJM, Tromp M, et al."
    title: "Quality of outpatient parenteral antimicrobial therapy (OPAT) care from the patient's perspective: a qualitative study"
    container: "BMJ Open"
    year: 2018
    detail: "8(11):e024564"
    pmid: "30420352"
    doi: "10.1136/bmjopen-2018-024564"
  - authors: "Twiddy M, Czoski Murray CJ, Mason SJ, et al."
    title: "A qualitative study of patients' feedback about Outpatient Parenteral Antimicrobial Therapy (OPAT) services in Northern England: implications for service improvement"
    container: "BMJ Open"
    year: 2018
    detail: "8(1):e019099"
    pmid: "29326190"
    doi: "10.1136/bmjopen-2017-019099"
  - authors: "Keller SC, Cosgrove SE, Arbaje AI, et al."
    title: "It's Complicated: Patient and Informal Caregiver Performance of Outpatient Parenteral Antimicrobial Therapy-Related Tasks"
    container: "American Journal of Medical Quality : the Official Journal of the American College of Medical Quality"
    year: 2019
    detail: "35(2):133-146"
    pmid: "31161769"
    doi: "10.1177/1062860619853345"
  - authors: "Walls G, McGrath L, Herdman MT, et al."
    title: "Patient-reported Perceptions, Experiences, and Preferences Around Intravenous and Oral Antibiotics for the Treatment of Staphylococcus aureus Bacteremia: A Descriptive Qualitative Study"
    container: "Clinical Infectious Diseases : an Official Publication of the Infectious Diseases Society of America"
    year: 2026
    detail: "82(4):e635-e642"
    pmid: "40988120"
    doi: "10.1093/cid/ciaf522"
  - authors: "Noble AL, Patel S, Birnie E, et al."
    title: "2026 Updated good practice recommendations for outpatient parenteral antimicrobial therapy (OPAT) in adults and children in the UK"
    container: "JAC-antimicrobial Resistance"
    year: 2026
    detail: "8(2):dlag044"
    pmid: "42028542"
    doi: "10.1093/jacamr/dlag044"
  - authors: "Harvey EJ, De Brún C, Casale E, et al."
    title: "Influence of factors commonly known to be associated with health inequalities on antibiotic use in high-income countries: a systematic scoping review"
    container: "Journal of Antimicrobial Chemotherapy"
    year: 2023
    detail: "78(4):861-870"
    pmid: "36814075"
    doi: "10.1093/jac/dkad034"
  - authors: "Harvey EJ, Hand K, Weston D, et al."
    title: "Development of National Antimicrobial Intravenous-to-Oral Switch Criteria and Decision Aid"
    container: "Journal of Clinical Medicine"
    year: 2023
    detail: "12(6)"
    pmid: "36983089"
    doi: "10.3390/jcm12062086"
  - authors: "Staples JA, Ho M, Ferris D, et al."
    title: "Outpatient Versus Inpatient Intravenous Antimicrobial Therapy: A Population-Based Observational Cohort Study of Adverse Events and Costs"
    container: "Clinical Infectious Diseases : an Official Publication of the Infectious Diseases Society of America"
    year: 2022
    detail: "75(11):1921-1929"
    pmid: "35439822"
    doi: "10.1093/cid/ciac298"
  - authors: "Alkuwaiti MA, Al-Harbi FA, Alkuwaiti FA, et al."
    title: "Comparing the Safety and Efficacy of Outpatient Parenteral Antibiotic Therapy Versus Hospital-Based Antibiotic Therapy in Patients with Infective Endocarditis: A Systematic Review and Meta-Analysis"
    container: "American Journal of Therapeutics"
    year: 2026
    detail: "33(5):e384-e394"
    pmid: "42661246"
    doi: "10.1097/MJT.0000000000002213"
  - authors: "Hasegawa S, Tholany J, Healy H, et al."
    title: "Patient outcomes following home-based outpatient parenteral antimicrobial therapy and facility-based outpatient parenteral antimicrobial therapy: a systematic review and meta-analysis"
    container: "Antimicrobial Stewardship & Healthcare Epidemiology : ASHE"
    year: 2023
    detail: "3(1):e169"
    pmid: "38028929"
    doi: "10.1017/ash.2023.458"
  - authors: "Durojaiye OC, Fiori C, Maulion KJ, et al."
    title: "Comparing Self-Administered Outpatient Parenteral Antimicrobial Therapy (S-OPAT) with Alternative Delivery Models: Risk Factors for Treatment Failure and Complications in a UK Cohort"
    container: "Pathogens"
    year: 2026
    detail: "15(9)"
    pmid: "42796749"
    doi: "10.3390/pathogens15090981"
  - authors: "McClintock S, Stupart D, Hoh SM, et al."
    title: "Oral versus intravenous antibiotics in the treatment of uncomplicated colonic diverticulitis: results of a randomized non-inferiority control trial"
    container: "ANZ Journal of Surgery"
    year: 2023
    detail: "94(3):397-403"
    pmid: "37962086"
    doi: "10.1111/ans.18768"
  - authors: "Juskowich JJ, Thompson JM, Bage SD, et al."
    title: "Using the Comparing Oral versus Parenteral Antimicrobial Therapy (COPAT) Clinical Trial to Influence Institutional Practice Transformation Towards Earlier Transition to Oral Antibiotics"
    container: "Clinical Infectious Diseases : an Official Publication of the Infectious Diseases Society of America"
    year: 2026
    detail: "82(4):e674-e681"
    pmid: "41419216"
    doi: "10.1093/cid/ciaf707"
  - authors: "National Institute for Health and Care Excellence"
    title: "Antimicrobial stewardship: systems and processes for effective antimicrobial medicine use (NG15)"
    container: "NICE"
    year: 2015
    url: "https://www.nice.org.uk/guidance/ng15"
  - authors: "Antimicrobial Resistance Collaborators"
    title: "Global burden of bacterial antimicrobial resistance in 2019: a systematic analysis"
    container: "Lancet (London, England)"
    year: 2022
    detail: "399(10325):629-655"
    pmid: "35065702"
    doi: "10.1016/S0140-6736(21)02724-0"
  - authors: "Peter S, Oberröhrmann C, Pfaff H, et al."
    title: "Exploring patients' perspectives: a mixed methods study on Outpatient Parenteral Antimicrobial Therapy (OPAT) experiences"
    container: "BMC health services research"
    year: 2024
    detail: "24(1):544"
    pmid: "38685017"
    doi: "10.1186/s12913-024-11017-9"
  - authors: "Maaskant JM, de Vries T, Volle L, et al."
    title: "Clinical and patient-reported outcomes of self-administered outpatient parenteral antimicrobial treatment (S-OPAT): a scoping review"
    container: "Infection"
    year: 2025
    detail: "53(5):2083-2102"
    pmid: "40354030"
    doi: "10.1007/s15010-025-02549-1"
  - authors: "Chapman AL, Seaton RA, Cooper MA, et al."
    title: "Good practice recommendations for outpatient parenteral antimicrobial therapy (OPAT) in adults in the UK: a consensus statement"
    container: "The Journal of antimicrobial chemotherapy"
    year: 2012
    detail: "67(5):1053-62"
    pmid: "22298347"
    doi: "10.1093/jac/dks003"
  - authors: "Norris AH, Shrestha NK, Allison GM, et al."
    title: "2018 Infectious Diseases Society of America Clinical Practice Guideline for the Management of Outpatient Parenteral Antimicrobial Therapy"
    container: "Clinical infectious diseases : an official publication of the Infectious Diseases Society of America"
    year: 2019
    detail: "68(1):e1-e35"
    pmid: "30423035"
    doi: "10.1093/cid/ciy745"
  - authors: "Alsowaida YS, Benitez G, Bin Saleh K, et al."
    title: "Effectiveness and Safety of Ceftriaxone Compared to Standard of Care for Treatment of Bloodstream Infections Due to Methicillin-Susceptible Staphylococcus aureus: A Systematic Review and Meta-Analysis"
    container: "Antibiotics (Basel, Switzerland)"
    year: 2022
    detail: "11(3)"
    pmid: "35326838"
    doi: "10.3390/antibiotics11030375"
  - authors: "Maraolo AE, Nobile M, Gentile I"
    title: "Ceftriaxone for methicillin-susceptible Staphylococcus aureus bloodstream infections is associated with increased short-term mortality: a systematic review and meta-analysis"
    container: "Annals of medicine"
    year: 2026
    detail: "58(1):2667672"
    pmid: "42112603"
    doi: "10.1080/07853890.2026.2667672"
  - authors: "Onorato L, De Luca I, Ferrante M, et al."
    title: "Oral Stepdown Therapy for Gram-Negative Bloodstream Infections: A Systematic Review and Meta-Analysis"
    container: "European journal of clinical investigation"
    year: 2026
    detail: "56(8):e70244"
    pmid: "42593719"
    doi: "10.1111/eci.70244"
---

## The standing claim

Outpatient parenteral antimicrobial therapy exists so that people who need intravenous antibiotics can have them at home rather than in a bed. The evidence has moved the domain's centre of gravity one step earlier: for the infections that have been tested, the largest gain is often **not giving intravenous antibiotics at all**, because oral treatment is non-inferior and the line brings harms of its own. That is firmly shown for complex bone and joint infection, and shown at lower certainty for stable endocarditis and low-risk *Staphylococcus aureus* bloodstream infection. For the people who still need intravenous treatment, home treatment in a governed service has not been shown to be less safe than hospital, but no randomised trial has compared them, and nothing at all has been studied for frail older people specifically.

## What happens to people treated at home

In the UK's national registry, 2015 to 2019, nine in ten outpatient courses ended with the infection cured or improved, skin and soft-tissue infection was the commonest reason, and the average adult course was about 17 days (Gilchrist et al., 2022); submission is voluntary, so the services that report may not be typical. In one UK teaching hospital, about one in ten patients was admitted unplanned within 30 days, most often because the infection worsened or did not respond, with risk rising with age, comorbidity, earlier admissions and infection of the heart or blood vessels (Durojaiye et al., 2018). These are graded **moderate** as frequencies; the predictors, from one centre, are **low**.

## What lines and antibiotics do

**The line is a harm in its own right.** In the OVIVA trial, intravenous catheter complications occurred in 9.4% of people treated intravenously against 1.0% of those on oral therapy (Li et al., 2019), randomised evidence graded **high**. Peripherally inserted central catheters carry more than twice the thrombosis risk of other central lines (Chopra et al., 2013), and in 2,824 outpatient-therapy patients across 69 Michigan hospitals, shorter midline catheters had fewer major complications than PICCs (0.8% against 3.4%), most clearly for courses of 14 days or fewer (Paje et al., 2025). Both are observational, so **low**.

**So is every antibiotic day.** In one US academic centre, one in five adult general-medicine inpatients given antibiotics had an associated adverse drug event within 30 days (Tamma et al., 2017). That each extra ten days adds risk is plausible and was observed, but longer courses go to sicker patients, so the causal part is **low**.

## What the evidence settles

**Oral treatment is non-inferior to intravenous in complex bone and joint infection.** OVIVA, 1,054 adults in 26 NHS hospitals, found treatment failure at one year of 13.2% with oral against 14.6% with intravenous treatment, within the non-inferiority margin, with far fewer line complications and about £2,740 saved per patient (Li et al., 2019; Scarborough et al., 2019). This is **high**. A 2025 meta-analysis of nine trials confirmed no difference in failure, with one caveat worth carrying: excluding fracture-related infection, recurrence favoured intravenous treatment (RR 1.47) (Lima et al., 2025).

**It extends, at lower certainty, to other serious infections.** In stable left-sided endocarditis, switching to oral treatment after at least ten days of intravenous treatment was non-inferior in one open-label trial of 400 patients (Iversen et al., 2018), and the Cochrane review that includes it rates its evidence low for high risk of bias (Martí-Carvajal et al., 2020). In low-risk *S. aureus* bloodstream infection, an early oral switch was non-inferior in a trial stopped for slow recruitment at 215 of a planned 430, with a margin widened to 10 points when the sample was cut and serious adverse events numerically more common with oral switch (Kaasch et al., 2024); only one in 24 people screened was eligible. Both are graded **low**.

**Shorter courses are as good as longer ones.** For bloodstream infection, seven days of treatment was non-inferior to fourteen for 90-day death in 3,608 patients in 74 hospitals across seven countries, more than half of them in intensive care (BALANCE Investigators, 2024), which is **high**. Across trials in pneumonia, urinary and intra-abdominal infection, shorter courses showed no significant difference in efficacy (Royer et al., 2018). Hospital antibiotic stewardship shortens courses by about two days without raising deaths, at high certainty (Davey et al., 2017).

## What people say

People treated at home value being out of hospital and want to feel safe: a named lead, joined-up teams, clear information and a say in decisions (Berrevoets et al., 2018). In four NHS trusts, outcomes were good but experience depended on circumstances, looking after oneself was harder than expected, and anxiety was eased by staff taking time to reassure and explain (Twiddy et al., 2018). Managing a line at home asks a lot, from learning the skills to troubleshooting failures (Keller et al., 2019). And people treated for *S. aureus* bacteraemia mostly preferred oral antibiotics for the independence they gave, while believing intravenous ones more effective (Walls et al., 2026). That belief is the first-principles question below, and the trials answer it. Experience here is graded **moderate** for the two syntheses of patients' accounts and **low** for the single studies.

## What the NHS asks, and what it measures

The UK good practice recommendations, updated in 2026 and read in full for this assessment, set the service model: a team including at minimum a medically qualified clinician, an infection specialist, a specialist nurse and a clinical antimicrobial pharmacist; agreed management plans; blood tests at least weekly while on intravenous treatment; and oral therapy "always" in preference to intravenous where efficacy is equivalent (Noble et al., 2026). The recommendations state plainly that most of the evidence behind them is observational, so they carry no levels of evidence, and on older people they say that collaborative care with frailty services may improve outcomes, "although no data on this were identified". NICE NG15 (2015) asks prescribers to consider reviewing intravenous antimicrobials at 48 to 72 hours in all settings, including outpatient services, and to switch to oral where possible. National intravenous-to-oral switch criteria, 24 of them, were agreed by a UK Delphi panel in 2023 and await clinical validation (Harvey et al., 2023). NHS England's 2025 guidance to integrated care boards on OPAT could not be read at source for this assessment, so nothing is said here about its content.

**What is measured is voluntary.** The national registry is the only outcome measure, and services choose whether to submit (Gilchrist et al., 2022). No national measure of switch rates, review at 48 to 72 hours or line complications was found.

## Home or hospital: the open comparison

In British Columbia's population data, 1,842 matched patients who finished intravenous treatment at home had similar adverse events, more readmissions, less *C. difficile*, fewer deaths and 40% lower costs over 90 days than those who finished in hospital (Staples et al., 2022). In endocarditis, five comparative observational studies found lower mortality with outpatient treatment, with very high heterogeneity (Alkuwaiti et al., 2026), and home-based and facility-based outpatient therapy did not differ significantly (Hasegawa et al., 2023). The obvious bias, that sicker people stay in hospital, means none of this settles the question; it is graded **very low**. What can be said is that a well-run outpatient service has not been shown to be less safe, and that readmission is the risk to manage. Self-administration at home looks comparable to nurse- or clinic-delivered treatment in one UK cohort of 1,064 episodes, with failure more likely in older and more comorbid patients and those with central lines (Durojaiye et al., 2026).

## What good looks like, chosen on outcomes

We define good by cure achieved with the fewest days on a line and in hospital, and choose exemplars on evidence that a model moves those, not on reputation.

**The exemplar is a model: oral-first treatment, with a governed outpatient service for those who still need a line.** OVIVA is the trial that reframed practice, and it ran in NHS hospitals; the UK recommendations already write oral-first into the service model. This is not a claim that the NHS delivers it best: no outcome data compare OPAT services between countries, and the only cross-system description read here, that the Republic of Ireland runs a single national OPAT pathway while elsewhere OPAT remains ad hoc, carries no outcomes (Noble et al., 2026).

**Abroad, what is available is trials, not systems.** POET in Denmark and SABATO in four European countries extended oral switch beyond bone and joint infection; a single-centre Australian trial treated uncomplicated diverticulitis at home with oral antibiotics as safely as intravenous ones (McClintock et al., 2023); and a pragmatic trial in one rural US health system, stopped early for a safety benefit, found early oral transition across infections needing two weeks or more of treatment had half the adverse events of continued intravenous therapy with equivalent efficacy (Juskowich et al., 2026). These show what the model can do; none is evidence that another system does better than the NHS.

## Through the lenses

Through the VAT lens, an intravenous line is often exchange-value activity, visible, countable and reassuring, that can be avoided without loss of cure; the **use value** is the cure achieved with days spent at home and fewer line complications. The patients' own preference for oral treatment, held alongside a belief that intravenous treatment works better, is McGilchrist's caution in miniature: the intervention that looks more serious is taken for the thing it was meant to serve. Cross-domain, oral switch and home treatment are admission-avoidance levers that connect directly to acute frailty ([D01](/domain/d01/)), and the question of what treatment is worth giving near the end of life connects to palliative care ([D03](/domain/d03/)).

{{< vat-profile "domain" "D05" >}}

## Confidence and limits

The oral-switch evidence is high for bone and joint infection and low elsewhere, in selected stable patients. The home-against-hospital comparison is observational throughout. The national standards are consensus built on mostly observational evidence, and the registry is voluntary. The ceftriaxone question for *S. aureus* bloodstream infection has only observational evidence, the newer of it showing a short-term mortality signal. NHS England's 2025 guidance and the IDSA guideline's full text could not be read at source.

## What we are watching

Uptake and validation of the national switch criteria; whether oral switch is tested in higher-risk *S. aureus* bloodstream infection and in Gram-negative bloodstream infection by trial rather than cohort; whether any trial compares outpatient with inpatient completion; whether OPAT outcomes for frail older people are measured at all; and whether line choice shifts towards shorter devices where courses are short.
