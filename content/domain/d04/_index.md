---
title: Therapies and AHPs
domain_code: D04
description: Coordinated multidisciplinary teams keep more people alive, independent and at home; specific therapies add smaller gains; more therapy sooner is not reliably better; reablement, the national first option, rests on very uncertain and mixed evidence
assessment:
  version: 3
  assessed: '2026-10-21'
  next_review: 2027-01
  prior_versions:
  - version: 2
    assessed: '2026-10-18'
    note: Rewritten on the D04 foundations. NICE NG74 and NG236 are described from their text, read at source; the Urgent Community Response 70% threshold is no longer stated, because it could not be read. Reablement is re-graded as very uncertain and mixed rather than unproven on one null review, with the positive Norwegian and Japanese trials and the null Swedish and Australian ones. Adds the harm of delayed swallowing assessment, care-home falls prevention, SPRINTT, the null prehabilitation trial, swallowing therapy, and the evidence that more therapy in hospital barely changes daily living
    url: "/assessments/d04-v2/"
  - version: 1
    assessed: '2026-06-18'
    note: Re-assessed under the pattern grading criteria v0.3. Two source titles and one author list corrected to the papers' own; the stroke supported-discharge benefit is 'greatest with' a coordinated team rather than 'only'; the evidence is moderate-grade, not high; dementia rehabilitation's null secondary outcomes restored; four unsourced claims removed; 'decided early' now stated as a hypothesis
    url: "/assessments/d04-v1/"
foundations:
  built: "2026-10-21"
  record: "https://github.com/The-Value-Forge/tvf-pipeline-spike/blob/main/docs/audits/d04-foundations-2026-10.md"
  titles:
    natural_history: "How function is lost after illness and injury, and how much comes back on its own"
    setting_harms: "What the care setting itself does to function, and how sure we are it is the cause"
  reading: "Function is what this domain protects, and the baseline is sobering. After a hip fracture, only four to six in ten people regain the mobility they had, and most recovery that will happen comes within six months. After a stroke, between a third and three quarters have difficulty swallowing, which is associated with three times the risk of pneumonia, and every day's delay in a specialist swallowing assessment goes with more pneumonia. In stroke units, patients spend more than half the therapeutic day in bed and most of it alone. The firmest evidence here is for organised, coordinated teams rather than for any single therapy: stroke unit care leaves six more people in every hundred living at home, and early supported discharge works when a coordinated team delivers it. Exercise prevents falls in the community (high certainty) and in care homes, but only while it continues. Pulmonary rehabilitation improves quality of life in COPD, and focused occupational therapy and speech and language therapy help after stroke. More therapy is not simply better: starting a high dose within a day of stroke made outcomes worse, extra exercise in hospital barely changes daily living, and home prehabilitation before surgery did not help frail older people. Reablement, which NICE makes the first option for people being considered for home care, rests on very uncertain and mixed evidence. The national standards that exist count how fast services respond, not what people can do afterwards."
  natural_history:
    - id: D04-natural_history-0
      claim: "After a hip fracture, only four to six in ten people regain the mobility and everyday abilities they had before, most of the recovery that will happen comes within six months, and one to two in ten move into a care home."
      claim_type: natural_history
      confidence: moderate
      outcome: "Mobility and independence"
      evidence: "Review of 38 cohort studies: 40% to 60% recovered pre-fracture mobility and instrumental activities; 40% to 70% regained independence in basic self-care; 20% to 60% of those independent before needed help one and two years later; 10% to 20% institutionalised in Western countries; worse outcomes from residential care (Dyer et al., 2016). Narrative synthesis of observational studies, mostly Western, consistent in direction; the authors note the figures show the range of current outcomes, not what better care could achieve."
      pmids: ["27590604"]
    - id: D04-natural_history-1
      claim: "Between a third and three quarters of people have difficulty swallowing after a stroke, depending on how carefully it is looked for, and swallowing difficulty is associated with about three times the risk of pneumonia."
      claim_type: natural_history
      confidence: moderate
      outcome: "Dysphagia and pneumonia"
      evidence: "Systematic review of 24 studies: incidence 37% to 45% by cursory screening, 51% to 55% by clinical testing, 64% to 78% by instrumental testing; pneumonia RR 3.17 (2.07 to 4.87) with dysphagia, RR 11.56 with confirmed aspiration (Martino et al., 2005). From 2005, and the relative risks are pooled from few studies."
      pmids: ["16269630"]
    - id: D04-natural_history-2
      claim: "About a third of people with stroke have aphasia, a loss of language that affects speaking, understanding, reading or writing, and it goes with more deaths in hospital, more disability and fewer returns home."
      claim_type: natural_history
      confidence: moderate
      outcome: "Aphasia"
      evidence: "50 studies of unselected stroke patients: median frequency 30% in acute and 34% in rehabilitation settings, from 9% to 62% by stroke type and setting, 2% to 12% lower after a year; in-hospital death OR 2.7, disability at two years OR 1.7, returning home less often OR 1.4 (Flowers et al., 2016)."
      pmids: ["27063364"]
    - id: D04-natural_history-3
      claim: "Sarcopenia, the loss of muscle mass and strength, affects between one in ten and one in four older adults depending on the definition used."
      claim_type: natural_history
      confidence: moderate
      outcome: "Sarcopenia"
      evidence: "151 studies, 692,056 people: 10% to 27% in people aged 60 or over across classifications; severe sarcopenia 2% to 9% (Petermann-Rocha et al., 2021). The spread comes from both the diagnostic criteria and the population studied, with regional differences."
      pmids: ["34816624"]
  setting_harms:
    - id: D04-setting_harms-0
      claim: "In stroke units, patients spend more than half the therapeutic day resting in bed and are alone for more than 60% of it, with only an eighth of the day in activity that could prevent complications."
      claim_type: system_state
      confidence: low
      outcome: "Time active"
      evidence: "Observation every 10 minutes from 8am to 5pm in five metropolitan stroke units in Australia, patients within 14 days of stroke: more than 50% resting in bed, 28% sitting out, 13% in activity with potential to aid recovery; only nine were restricted to bed (Bernhardt et al., 2004). Small and from 2004; the immobility harm itself is set out on the acute frailty page."
      pmids: ["14988574"]
    - id: D04-setting_harms-1
      claim: "After a stroke, each day's delay in a specialist swallowing assessment goes with more pneumonia."
      claim_type: exposure_harm
      confidence: low
      outcome: "Stroke-associated pneumonia"
      evidence: "63,650 patients in the national stroke registry for England and Wales: the longest delays to speech and language therapy assessment, adjusted OR 2.01 (1.76 to 2.30), and to bedside screening, OR 1.14; risk rising about 1% in absolute terms per day of delay (Bray et al., 2016). A review of 12 studies points the same way, with heterogeneity too great to pool (Eltringham et al., 2018); a linked national survey found no association between the type of screening protocol and pneumonia (Eltringham et al., 2021). Observational, with a dose–response, but sicker patients may be assessed later; graded low."
      pmids: ["27298147", "30199856", "34915473"]
    - id: D04-setting_harms-2
      claim: "Inactivity in hospital is a harm of the setting for older people; its evidence is set out on the acute frailty page."
      claim_type: exposure_harm
      confidence: low
      outcome: "Function"
      evidence: "Low mobility in hospital goes with worse outcomes, and experimental bed rest weakens healthy older muscle, but how far the link is cause rather than marker is graded low there (see D01). Here the relevant point is that the remedy has been tested: in older medical inpatients, exercise in hospital may make little difference to daily living at discharge (Barthel +1.8 against a minimal important difference of 11; low certainty) and probably does not cause more falls (Hartley et al., 2022), although one single-centre trial in people with a mean age of 87 reversed the functional loss of usual care (Martínez-Velilla et al., 2019)."
      pmids: ["36355032", "30419096"]
  settled:
    - id: D04-settled-0
      claim: "Organised stroke unit care, a coordinated multidisciplinary team, leaves more people alive, independent and living at home a year after a stroke; the benefit did not appear to depend on age or stroke severity."
      claim_type: effect
      confidence: moderate
      outcome: "Alive, independent, at home"
      evidence: "Cochrane, 29 trials, 5,902 people: poor outcome OR 0.77 (0.69 to 0.87), death OR 0.76, moderate quality; per 100 people, two more survivors, six more living at home and six more living independently; benefit greatest in a dedicated stroke ward; no longer stays (Langhorne et al., 2020)."
      pmids: ["32324916"]
      vat:
        reaches: place
        person: not_shown
        person_confidence: very_low
        cost: unchanged
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "Death, death or institutional care, and death or dependency fell at a median of one year (moderate quality); subjective health status was measured only at very low quality with no benefit reported, and there was no indication of a longer hospital stay."
        falsifier: "An adequately powered trial finding no difference between stroke unit and general ward care in being alive and living at home at one year, or a measure of self-reported health or quality of life showing no gain."
    - id: D04-settled-1
      claim: "Early supported discharge after stroke, delivered by a coordinated team to selected people with moderate disability, shortens the hospital stay by about six days and reduces long-term dependency and care-home admission, without changing deaths."
      claim_type: effect
      confidence: moderate
      outcome: "Dependency, institutional care, length of stay"
      evidence: "Cochrane, 17 trials, 2,422 people: stay −5.5 days; death or dependency OR 0.80 (0.67 to 0.95), five fewer poor outcomes per 100; death or institutional care OR 0.75; moderate grade; participants a selected older group with moderate disability; the advantage for a coordinated team was suggestive only (P = 0.06); weaker at one and five years; costs from 23% lower to 15% higher (Langhorne et al., 2017)."
      pmids: ["28703869"]
      vat:
        reaches: place
        person: not_shown
        person_confidence: low
        cost: reduced
        accompanied: unmeasured
        carers: measured
        equity: unstratified
        note: "Hospital stay fell by about 5.5 days and death or institutional care (OR 0.75) and death or dependency fell, with no clear difference in patients' subjective health status or mood, nor in carers' subjective health, mood or satisfaction."
        falsifier: "Trials of coordinated early supported discharge finding no reduction in death or institutional care, or a longer total time in hospital, or worse self-reported health for patients or carers."
    - id: D04-settled-2
      claim: "Exercise, especially balance and functional training, prevents falls in older people living in the community: about a quarter fewer falls and a sixth fewer people falling."
      claim_type: effect
      confidence: high
      outcome: "Falls"
      evidence: "Cochrane, 108 trials, 23,407 people: rate of falls RaR 0.77 (0.71 to 0.83) and fallers RR 0.85, both high certainty; balance and functional exercise RaR 0.76, high; fall-related fractures RR 0.73, low; little difference to quality of life; trial participants mean age 76 and 77% women, and trials of people after stroke excluded (Sherrington et al., 2019)."
      pmids: ["30703272"]
      vat:
        reaches: harm
        person: not_shown
        person_confidence: low
        cost: unmeasured
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "Rate of falls (RaR 0.77) and number of fallers (RR 0.85) fell at high certainty, while health-related quality of life showed little important difference (SMD −0.03, low certainty)."
        falsifier: "Large trials of balance and functional exercise in community-dwelling older people finding no reduction in the rate of falls or number of fallers."
    - id: D04-settled-3
      claim: "In care homes, exercise and tailored multifactorial programmes reduce falls, but the benefit of exercise disappears when it stops."
      claim_type: effect
      confidence: moderate
      outcome: "Falls"
      evidence: "Cochrane, 104 trials, 68,964 participants: multifactorial programmes tailored to the resident with staff engagement, rate of falls RaR 0.61 (0.54 to 0.69), moderate; active exercise RaR 0.68 (0.51 to 0.91), moderate; after exercise stops, no effect on falls, high certainty; in residents with cognitive impairment, exercise may reduce falling (RR 0.72, low); medication review alone very uncertain (Dyer et al., 2025). In hospitals, exercise has little or no clear effect on falls, while tailored education probably reduces them (McLennan et al., 2026)."
      pmids: ["40832852", "42084046"]
      vat:
        reaches: harm
        person: unmeasured
        cost: unmeasured
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "In care homes, tailored multifactorial programmes (RaR 0.61) and active exercise (RaR 0.68) reduced the rate of falls, with no effect once exercise stopped; in hospitals, tailored education probably reduced falls; no person-judged outcome is reported in either abstract."
        falsifier: "Trials of tailored multifactorial programmes or sustained exercise in care homes finding no reduction in the rate of falls or number of fallers."
    - id: D04-settled-4
      claim: "Pulmonary rehabilitation improves breathlessness and walking distance in COPD, and after an exacerbation it improves quality of life and walking distance; the effect on readmission is uncertain."
      claim_type: effect
      confidence: moderate
      outcome: "Quality of life, exercise capacity"
      evidence: "COPD, 65 trials, 3,822 people with a mean age of 62: dyspnoea +0.79 on the CRQ, moderate; fatigue and mastery low; six-minute walk +44 m (McCarthy et al., 2015). After an exacerbation, 20 trials: quality of life (SGRQ −7.80) and walk distance (+62 m) high quality; readmission OR 0.44, moderate, with high heterogeneity and smaller effects in newer trials; mortality not significant, low (Puhan et al., 2016). Moderate overall: high after an exacerbation, moderate to low in stable disease, and indirect for frail older people."
      pmids: ["25705944", "27930803"]
      vat:
        reaches: person
        person: shown
        person_confidence: moderate
        cost: unmeasured
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "Health-related quality of life (CRQ dyspnoea +0.79, moderate; SGRQ −7.80 after an exacerbation, high) and six-minute walk distance improved; readmission fell (OR 0.44) with high heterogeneity, and the time the programme itself takes was not measured."
        falsifier: "Trials of pulmonary rehabilitation in COPD finding no clinically important difference in CRQ or SGRQ scores against usual care."
    - id: D04-settled-5
      claim: "After stroke, occupational therapy focused on everyday self-care improves it and spares about one person in nine a poor outcome."
      claim_type: effect
      confidence: moderate
      outcome: "Self-care"
      evidence: "Nine trials, 1,258 participants: self-care performance SMD 0.18 (0.04 to 0.32); death, deterioration or dependency OR 0.67 (0.51 to 0.87), 11 fewer per 100 (Legg et al., 2007). Not GRADE-rated, and the review is from 2007."
      pmids: ["17901469"]
      vat:
        reaches: function
        person: unmeasured
        cost: unmeasured
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "Personal activities of daily living performance improved (SMD 0.18) and death, deterioration or dependency fell (OR 0.67); no person-judged outcome was reported."
        falsifier: "Trials of occupational therapy targeted at personal activities of daily living after stroke finding no improvement in self-care performance or no reduction in dependency."
    - id: D04-settled-6
      claim: "Speech and language therapy improves functional communication after stroke; there is some indication that higher intensity helps more, but that benefit is confounded by more people dropping out."
      claim_type: effect
      confidence: moderate
      outcome: "Functional communication"
      evidence: "Cochrane, 57 trials, 3,002 participants: against no therapy, functional communication SMD 0.28 (0.06 to 0.49), plus reading, writing and expression; benefits not evident at follow-up on smaller numbers; some indication that high intensity, dose or duration may be beneficial, confounded by a significantly higher dropout rate (Brady et al., 2016)."
      pmids: ["27245310"]
      vat:
        reaches: function
        person: unmeasured
        cost: unmeasured
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "Functional communication (SMD 0.28), reading, writing and expressive language improved against no therapy, without evident benefit at follow-up; higher-intensity therapy had a higher dropout rate."
        falsifier: "Trials of speech and language therapy for aphasia after stroke finding no improvement in functional communication against no therapy."
    - id: D04-settled-7
      claim: "After hip fracture surgery, rehabilitation in hospital by a multidisciplinary team supervised by a geriatrician, rehabilitation physician or other appropriate physician probably reduces death or the move into a care home."
      claim_type: effect
      confidence: moderate
      outcome: "Death or decline in residence"
      evidence: "Cochrane, 28 trials, 5,351 people: inpatient multidisciplinary rehabilitation, poor outcome RR 0.88 (0.80 to 0.98), moderate certainty, 25 treated to prevent one; mobility RR 0.83, low; home-based rehabilitation after supported discharge very low certainty (Handoll et al., 2021)."
      pmids: ["34766330"]
      vat:
        reaches: place
        person: not_shown
        person_confidence: very_low
        cost: unmeasured
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "Death or deterioration in residential status fell (RR 0.88, moderate certainty) and poorer mobility may have fallen (low); quality of life came from one study at very low certainty and long-term hip pain was not reported."
        falsifier: "Trials of physician-supervised inpatient multidisciplinary rehabilitation after hip fracture finding no reduction in death or move to institutional care at six to 12 months."
    - id: D04-settled-8
      claim: "For older people with frailty, exercise may improve frailty scores, strength, walking speed and physical performance; a large multicomponent trial reduced mobility disability in those with the lowest performance; and home rehabilitation based on activity or exercise improves basic self-care a little in pooled trials. However, a large UK trial of 24 weeks of extended home exercise after hospital discharge, in people with moderate to severe frailty (Clinical Frailty Scale 5 to 7), found no benefit on physical quality of life or functional independence at 12 months."
      claim_type: effect
      confidence: low
      confidence_history:
        - date: "2026-11-21"
          confidence: low
          note: "Narrowed after the HERO trial (published here 12 June and 5 July 2026): extended home exercise after discharge did not improve physical quality of life or independence at 12 months. Confidence unchanged. Review panel, 21 November 2026."
      outcome: "Physical function, mobility"
      evidence: "37 trials, 3,409 pre-frail and frail older adults: frailty score SMD −0.95, gait speed SMD 1.10, SPPB +1.14; certainty high to very low, with substantial heterogeneity (Luo et al., 2026). SPRINTT, 1,519 people aged 70 or over with physical frailty and sarcopenia in 11 European countries: physical activity plus nutritional counselling cut mobility disability in those with SPPB 3 to 7 (46.8% against 52.7%; HR 0.78), not in those with SPPB 8 or 9; persistent disability not significantly reduced (Bernabei et al., 2022). Home rehabilitation, 27 trials, 4,948 people with low physical performance or ADL difficulty, aged 74 to 87: activity-based programmes improved basic self-care (SMD 0.29, moderate), exercise-based programmes self-care and physical performance (low) (Högstedt et al., 2026). Low overall; moderate for SPRINTT's lower-performance group. HERO, 740 people at 15 NHS sites, 12-month physical component score adjusted mean difference -0.22 (-1.47 to 1.03); 64.7% completed follow-up and 45.9% completed the programme (Prescott et al., 2026)."
      pmids: ["42858639", "35545258", "42380867", "41557460"]
      vat:
        reaches: function
        person: not_shown
        person_confidence: low
        cost: unmeasured
        accompanied: unmeasured
        carers: unmeasured
        equity: stratified
        note: "Frailty scores, gait speed, SPPB and grip strength improved, with larger effects in the frail than the pre-frail; mobility disability fell only in SPRINTT participants with SPPB 3 to 7; activity- and exercise-based home rehabilitation improved basic self-care."
        falsifier: "Trials of exercise or multicomponent intervention in frail older people finding no improvement in physical performance or mobility disability, including in those with the lowest performance."
    - id: D04-settled-9
      claim: "Home-based prehabilitation before surgery did not improve disability or complications in older people with frailty."
      claim_type: effect
      confidence: moderate
      outcome: "Disability and complications after surgery"
      evidence: "Pragmatic trial in 13 Canadian centres, 847 people aged 60 or over with Clinical Frailty Scale 4 or more before elective non-cardiac surgery: disability 30 days after surgery not different (adjusted mean difference −1.4, −4.9 to 2.0), complications 50.1% against 47.7%; a median four weeks of prehabilitation; benefit on disability only among those completing more than three quarters of the exercises (McIsaac et al., 2026). One large trial, null on both primary outcomes."
      pmids: ["41335421"]
      vat:
        reaches: none
        person: unmeasured
        cost: unmeasured
        accompanied: unmeasured
        carers: unmeasured
        equity: stratified
        note: "In people with Clinical Frailty Scale 4 or more, patient-reported disability (WHODAS 2.0) 30 days after surgery and postoperative complications did not differ; health-related quality of life was a secondary outcome whose result the abstract does not give; the trial was confined to people with Clinical Frailty Scale 4 or more."
        falsifier: "A trial of home-based prehabilitation in frail older people finding lower postoperative disability or fewer complications than usual care."
    - id: D04-settled-10
      claim: "For difficulty swallowing after stroke, several therapies may improve swallowing, but the evidence is mostly low or very low certainty."
      claim_type: effect
      confidence: low
      outcome: "Swallowing"
      evidence: "Cochrane, 181 trials, 11,500 participants: behavioural interventions may reduce swallowing impairment and chest infection (low to very low); neuromuscular electrical stimulation and transcranial direct current stimulation probably reduce impairment (moderate); acupuncture probably reduces dysphagia at the end of the trial (moderate); limited by small trials at high or unclear risk of bias, publication bias and inconsistency (Wilkinson et al., 2026)."
      pmids: ["42573047"]
      vat:
        reaches: harm
        person: unmeasured
        cost: unmeasured
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "Swallowing impairment and dysphagia at the end of treatment fell with several therapies, and chest infection or pneumonia may have fallen with behavioural interventions (low certainty), in small trials at high or unclear risk of bias."
        falsifier: "Large, low-risk-of-bias trials of swallowing therapies after stroke finding no reduction in swallowing impairment or chest infection."
    - id: D04-settled-11
      claim: "Goal-directed cognitive rehabilitation, delivered at home mostly by occupational therapists, helps people with mild to moderate dementia who have a carer achieve the everyday goals they choose, with the gain sustained at nine months."
      claim_type: effect
      confidence: moderate
      outcome: "Goal attainment"
      evidence: "GREAT, 475 participants: self-rated goal attainment d = 0.97 at three months and 0.94 at nine, corroborated by carers; no difference in quality of life, mood or cognition; not cost-effective on QALYs; participants could not be masked (assessors were), and people without a carer were excluded (Clare et al., 2019)."
      pmids: ["30879470"]
      vat:
        reaches: person
        person: shown
        person_confidence: moderate
        cost: unmeasured
        accompanied: unmeasured
        carers: measured
        equity: unstratified
        note: "Participant-rated attainment of chosen goals improved at three and nine months (d = 0.97 and 0.94), corroborated by carers, with no difference in quality of life, mood or cognition; people without a carer were excluded."
        falsifier: "A trial of goal-directed cognitive rehabilitation in mild to moderate dementia finding no difference in self-rated goal attainment against usual treatment."
  experience:
    - id: D04-experience-0
      claim: "Stroke survivors judge rehabilitation by five things: their relationship with the professionals, how the service is delivered, how much say they have, their expectations, and their culture."
      claim_type: experience
      confidence: low
      outcome: "Satisfaction with rehabilitation"
      evidence: "Qualitative systematic review of 12 studies, in contexts the authors call quite limited (Abu Saydah et al., 2023)."
      pmids: ["37629455"]
    - id: D04-experience-1
      claim: "Older people in rehabilitation after brain injury describe their identity and their body changing, and a gap between expecting to return to normal and the reality of going home. Organisational and structural care deficiencies and health disparities can squeeze out their part in decisions and goal setting; communication, emotional support and family involvement help them adjust."
      claim_type: experience
      confidence: moderate
      outcome: "Rehabilitation experience"
      evidence: "Thematic synthesis of 17 mainly qualitative studies of older people with acquired brain injury (Lafiatoglou et al., 2021)."
      pmids: ["34397112"]
    - id: D04-experience-2
      claim: "Older people take up and keep up falls-prevention exercise when professionals or family support them, it is sociable, they can see the benefit and it is fun; practical obstacles, worries about exercise, poor health and lack of interest stop them. In the five studies that analysed it, both men and women saw women as more receptive to, and more in need of, falls-prevention messages."
      claim_type: experience
      confidence: moderate
      outcome: "Uptake of exercise"
      evidence: "Mixed-studies review of 25 studies, with considerably more women than men included; only five had a gender analysis, so the gender finding is low (Sandlund et al., 2017)."
      pmids: ["28212622"]
    - id: D04-experience-3
      claim: "Family carers of stroke survivors carry a heavy and lasting burden, and their needs for information, emotional support and access to services go unmet long after discharge."
      claim_type: experience
      confidence: moderate
      outcome: "Carer burden"
      evidence: "Meta-synthesis of eight qualitative studies, 139 carers (Zou et al., 2026); review of 13 studies of carers at least three months after discharge (Denham et al., 2020), which is what 'lasting' rests on."
      pmids: ["42696967", "32393074"]
  standards:
    - name: "Urgent Community Response: the two-hour standard"
      claim_type: system_state
      body: "NHS England"
      year: 2022
      status: "National standard"
      asks: "A response within two hours to people in crisis at home who would otherwise go to hospital. The 70% threshold given in the v2 assessment was not read at source in this session (england.nhs.uk returned nothing)."
      measured: "Response times, nationally. No measure of what people can do afterwards."
      evidence: "No outcome evaluation was found on PubMed."
      sources: ["https://www.england.nhs.uk/community-health-services/urgent-community-response-services/"]
    - name: "Intermediate care including reablement (NG74)"
      claim_type: system_state
      body: "NICE"
      year: 2017
      status: "Guideline, published 22 September 2017"
      asks: "Read at source. Offer reablement as a first option to people being considered for home care, if it has been assessed that reablement could improve their independence (1.4.2); consider it for people already using home care and for people living with dementia. Intermediate care is usually delivered for no longer than six weeks, and reablement most commonly by social care practitioners."
      measured: "No national outcome measure for reablement was found."
      evidence: "The trial evidence for reablement is very uncertain and mixed (first principles, below). A first-option recommendation rests on more than the trials currently show."
      sources: ["https://www.nice.org.uk/guidance/ng74/chapter/Recommendations"]
    - name: "Stroke rehabilitation in adults (NG236)"
      claim_type: system_state
      body: "NICE"
      year: 2023
      status: "Guideline, published 18 October 2023, replacing CG162"
      asks: "Read at source. Offer needs-based rehabilitation for at least 3 hours a day, on at least 5 days a week, across physiotherapy, occupational therapy and speech and language therapy (1.2.16); where a person cannot or does not wish to do that much, still offer therapy at least 5 days a week. Follow up within 72 hours of transfer from hospital, and screen for communication difficulties within 72 hours of stroke."
      measured: "Not established in this session; the national stroke audit reports therapy delivery, but its reports were not read."
      evidence: "More scheduled therapy is associated with more improvement across trials not matched for dose (Lohse et al., 2014, motor therapy only), but no trial tests three hours against less, a dose trial of upper-limb repetitions found no dose–response (Lang et al., 2016), and very early high-dose mobilisation was harmful (AVERT, 2015)."
      pmids: ["24867924", "27447365", "25892679"]
      sources: ["https://www.nice.org.uk/guidance/ng236/chapter/Recommendations"]
    - name: "Community rehabilitation outcomes"
      claim_type: system_state
      body: "No national standard found"
      year: 2026
      status: "None found"
      asks: "Nothing nationally on what people can do after community rehabilitation."
      measured: "Nothing found nationally. PubMed searches for evaluations of the intermediate care audit, the two-hour standard and stroke-audit therapy intensity in this session returned nothing."
      evidence: "None found in the sources searched. PubMed is the wrong place to look for a national audit, so the absence is not established; what can be said is that the standards read here measure flow and therapy time, not function afterwards."
      sources: ["https://pubmed.ncbi.nlm.nih.gov/?term=intermediate+care+older+people+England+national+audit+outcomes"]
  abroad:
    - id: D04-abroad-0
      country: "Australia"
      claim_type: effect
      model: "Restorative home care for older people referred for government-funded home care"
      finding: "In a trial of 750 people in Western Australia, the restorative group used fewer home-care hours (117 against 191), was less often approved for a higher level of care, had fewer emergency presentations and unplanned admissions (OR 0.69 each), and cost less overall over two years (ratio 0.83). A later Sydney trial of home reablement for 130 people with dementia missed its primary outcome. The Cochrane review rates the Western Australian trial's evidence very low."
      confidence: very_low
      pmids: ["24438385", "39824599"]
      vat:
        reaches: process
        person: not_shown
        person_confidence: very_low
        cost: reduced
        accompanied: unmeasured
        carers: measured
        equity: unstratified
        note: "Restorative home care used fewer home-care hours, cost less and had fewer emergency presentations and unplanned admissions over two years; the Sydney dementia trial found no difference in most outcomes, including health, well-being and carer outcomes, beyond fewer home hazards."
        falsifier: "A trial of restorative home care finding no reduction in home-care hours, unplanned admissions or total cost against standard home care."
    - id: D04-abroad-1
      country: "Sweden"
      claim_type: effect
      model: "Intensive home reablement by an interprofessional team for people applying for home care"
      finding: "In a trial of 237 older people, both groups improved and there was no difference between reablement and usual home care on quality of life, health, self-rated ability or physical tests, nor in home-care hours three months later. The authors called the groups equivalent, but it was not an equivalence design."
      confidence: low
      pmids: ["40211212"]
      vat:
        reaches: none
        person: not_shown
        person_confidence: low
        cost: unmeasured
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "Both groups improved, with no between-group difference in global quality of life, self-rated health and well-being, self-assessed performance, physical tests or home-care hours at three months; home-care hours are the service's time, not the person's, so cost is unmeasured."
        falsifier: "A longer trial finding interprofessional home reablement better than usual home care on self-reported health or quality of life, or reducing home-care hours."
  first_principles:
    - belief: "Reablement keeps people independent and reduces the care they need."
      parts:
        - claim: "Reablement improves independence."
          claim_type: effect
          confidence: very_low
          evidence: "Very uncertain and mixed. Cochrane, two trials, 811 people: function may be slightly better at nine to 12 months (SMD −0.30, −0.53 to −0.06), very low certainty (Cochrane et al., 2016). A Norwegian trial of 61 people found better self-rated activity performance at three and nine months (Tuntland et al., 2015); a Japanese trial of 375 people with mild disability, stopped early, found more independence from long-term care services (11.1% against 3.8%) (Hattori et al., 2019). Against them, reablement-based programmes showed no significant effect on chosen daily tasks in a 2026 meta-analysis (Högstedt et al., 2026), a Swedish trial found no difference from usual care (Gustafsson et al., 2025), and an Australian dementia trial missed its primary outcome (Jeon et al., 2025). Two narrative reviews disagree (Bennett et al., 2022; Buma et al., 2022). A 2015 review with narrower criteria found no eligible studies at all (Legg et al., 2015), which reflects how loosely reablement is defined."
          pmids: ["27726122", "26537789", "31627337", "42380867", "40211212", "39824599", "36461163", "36506663", "26374423"]
          vat:
            reaches: function
            person: not_shown
            person_confidence: very_low
            cost: unmeasured
            accompanied: unmeasured
            carers: unmeasured
            equity: unstratified
            note: "Function may be slightly better at nine to 12 months (very low certainty) and one small Norwegian trial found better self-rated performance on chosen activities, but quality of life was uncertain or unchanged, reablement-based programmes showed no effect on chosen tasks in pooled data, and the Swedish and Australian trials were null."
            falsifier: "Well-conducted trials of reablement finding no difference from usual home care in daily function or self-rated performance of chosen activities."
        - claim: "Reablement reduces care use and cost."
          claim_type: effect
          confidence: very_low
          evidence: "One Western Australian trial found fewer care hours and lower costs over two years (Lewin et al., 2014); the Cochrane review rates that evidence very low, with approval for a higher level of care RR 0.87 (0.77 to 0.98) (Cochrane et al., 2016); the Swedish trial found no certain difference in home-care hours (Gustafsson et al., 2025)."
          pmids: ["24438385", "27726122", "40211212"]
          vat:
            reaches: process
            person: not_shown
            person_confidence: very_low
            cost: unchanged
            accompanied: unmeasured
            carers: unmeasured
            equity: unstratified
            note: "One Western Australian trial found fewer home-care hours and lower costs over two years, and Cochrane found slightly less approval for a higher level of care (RR 0.87, very low certainty) with little or no difference in unplanned admissions (RR 0.94); the Swedish trial found no certain difference in home-care hours and quality of life was not improved; home-care hours and costs are the service's, not the person's time."
            falsifier: "Trials of reablement finding no reduction in home-care hours, higher-level care approvals or total cost against usual home care."
      verdict: "Reablement is sensible in design and is national guidance, but its trial evidence is very uncertain and points both ways: some trials find better function or less need for services, others find nothing. Nothing here shows it harms, and nothing shows reliably that it works. Activity- and exercise-based home rehabilitation does show small, firmer gains, which suggests the content matters more than the label."
    - belief: "More therapy is better."
      parts:
        - claim: "More therapy time gives more improvement."
          claim_type: effect
          confidence: low
          evidence: "Across stroke trials not matched for dose, more scheduled motor therapy improved outcomes, g = 0.35, with a dose–response (Lohse et al., 2014); higher-intensity speech and language therapy may do better, confounded by dropout (Brady et al., 2016). Against: in a randomised dose trial of upper-limb repetitions six months or more after stroke, no dose–response (Lang et al., 2016); in older medical inpatients, exercise in hospital may make little difference to daily living (Hartley et al., 2022)."
          pmids: ["24867924", "27245310", "27447365", "36355032"]
          vat:
            reaches: function
            person: not_shown
            person_confidence: low
            cost: unmeasured
            accompanied: unmeasured
            carers: unmeasured
            equity: unstratified
            note: "More scheduled motor therapy after stroke improved motor outcomes (g = 0.35) and higher-intensity speech therapy may improve communication with more dropout, but a randomised dose trial found no dose–response and extra inpatient exercise made no clinically important difference to daily living or quality of life; the time the extra therapy takes was not measured."
            falsifier: "Randomised dose trials finding no greater improvement in function with more therapy time."
        - claim: "Starting high-dose therapy as early as possible is better."
          claim_type: effect
          confidence: high
          evidence: "Very early, frequent, high-dose mobilisation within 24 hours of stroke reduced favourable outcomes (46% against 50%; OR 0.73) in AVERT, 2,104 patients in 56 stroke units (AVERT Trial Collaboration, 2015). High for this protocol. Its prespecified dose analysis, non-randomised, found more frequent short sessions associated with better outcomes and more minutes a day with worse (Bernhardt et al., 2016)."
          pmids: ["25892679", "26888985"]
          vat:
            reaches: none
            person: unmeasured
            cost: unmeasured
            accompanied: unmeasured
            carers: unmeasured
            equity: unstratified
            note: "Very early, high-dose mobilisation reduced favourable outcome at three months (46% against 50%; OR 0.73), with no reduction in immobility-related complications and deaths 8% against 7% (not significant); a non-randomised dose analysis linked more frequent short sessions with better outcomes and more minutes a day with worse."
            falsifier: "A trial finding very early, high-dose mobilisation after stroke improves the odds of a favourable outcome against usual care."
      verdict: "Dose matters in some settings, but the evidence that more is better is weaker than the guideline's three-hour figure suggests: the supportive analysis is indirect, a dose trial found no gradient, and 'more and sooner' failed its one large test. The evidence supports enough therapy, at the right time and in the right shape, not as much as possible as early as possible."
    - belief: "It is the individual therapist who makes the difference."
      parts:
        - claim: "Coordinated multidisciplinary teams improve outcomes."
          claim_type: effect
          confidence: moderate
          evidence: "Stroke unit care (Langhorne et al., 2020); early supported discharge, with a suggestive advantage for a coordinated team (Langhorne et al., 2017); hip fracture rehabilitation supervised by a physician-led multidisciplinary team (Handoll et al., 2021)."
          pmids: ["32324916", "28703869", "34766330"]
          vat:
            reaches: place
            person: not_shown
            person_confidence: low
            cost: reduced
            accompanied: unmeasured
            carers: measured
            equity: unstratified
            note: "Coordinated teams reduced death or institutional care after stroke and hip fracture and shortened stay with early supported discharge, with no clear difference in patients' or carers' subjective health and very low-certainty quality-of-life data."
            falsifier: "Trials comparing coordinated multidisciplinary teams with uncoordinated care finding no reduction in death or institutional care."
        - claim: "Single-discipline therapies help on their own."
          claim_type: effect
          confidence: moderate
          evidence: "Focused occupational therapy (Legg et al., 2007) and speech and language therapy (Brady et al., 2016) after stroke, though both were often delivered inside multidisciplinary settings, so 'on their own' has not been tested against team care."
          pmids: ["17901469", "27245310"]
          vat:
            reaches: function
            person: unmeasured
            cost: unmeasured
            accompanied: unmeasured
            carers: unmeasured
            equity: unstratified
            note: "Focused occupational therapy improved personal activities of daily living and speech and language therapy improved functional communication after stroke; neither abstract reports a person-judged outcome or tests the therapy against team care."
            falsifier: "Trials finding occupational therapy or speech and language therapy after stroke no better than no therapy on self-care or functional communication."
      verdict: "Both are true, and the bigger effect is the team. The largest and best-evidenced gains in this domain come from how the work is organised, not from any one profession."
  open:
    - id: D04-open-0
      question: "What intensity of therapy is right in community and home rehabilitation?"
      claim_type: effect
      confidence: very_low
      confidence_history:
        - date: "2026-11-29"
          confidence: very_low
          note: "Narrowed to name a 12-week trial of resistance training to failure in frail older adults that found no optimal intensity between 25% and 80% of maximum load for strength or physical performance; it had no untrained comparison group, was not home or community rehabilitation, and reported no outcome the person judges, so the question stays open. Confidence unchanged. Review panel, 29 November 2026."
          panel: "store/runs/2026-11-29/panel.yaml"
      evidence: "The dose–response evidence is from stroke trials and is contested (Lohse et al., 2014; Lang et al., 2016); in hospital, extra exercise for older medical inpatients may make little difference to daily living (Hartley et al., 2022); one 12-week Dutch trial of supervised, machine-based resistance training to failure in frail community-dwelling older adults (295 randomised, 234 analysed) found no optimal intensity between 25% and 80% of one-repetition maximum for strength or physical performance, with no non-training control and no outcome the person judges reported (Benali et al., 2026); no trial of community rehabilitation intensity for frail older people was found."
      pmids: ["24867924", "27447365", "36355032", "43095819"]
      vat:
        reaches: function
        person: not_shown
        person_confidence: low
        cost: unmeasured
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "Across stroke trials more scheduled motor therapy improved motor outcomes (g = 0.35), a dose trial found no dose–response on arm function, and extra exercise for older medical inpatients made no clinically important difference to daily living or quality of life; no community trial was found."
        falsifier: "A trial comparing rehabilitation intensities in community or home rehabilitation for frail older people finding a dose–response in daily function or quality of life."
    - id: D04-open-1
      question: "Does home rehabilitation after hip fracture or supported discharge help as much as inpatient rehabilitation?"
      claim_type: effect
      confidence: very_low
      evidence: "Very low certainty for supported discharge and home rehabilitation after hip fracture (Handoll et al., 2021). After formal rehabilitation has ended, a home exercise programme gave a modest gain in function (SPPB +0.8) in 232 people, a different question (Latham et al., 2014)."
      pmids: ["34766330", "24549550"]
      vat:
        reaches: function
        person: not_shown
        person_confidence: very_low
        cost: unmeasured
        accompanied: unmeasured
        carers: unmeasured
        equity: unstratified
        note: "Supported discharge and home rehabilitation after hip fracture showed little or no difference on poor outcome, quality of life or mortality at very low certainty; a home exercise programme after formal rehabilitation improved SPPB by 0.8."
        falsifier: "A trial comparing home rehabilitation or supported discharge with inpatient rehabilitation after hip fracture finding worse function, residence or quality of life with home rehabilitation."
    - id: D04-open-2
      question: "Does rehabilitation help people with moderate to severe dementia?"
      claim_type: effect
      confidence: very_low
      evidence: "Gains in goal attainment were in mild to moderate dementia (Clare et al., 2019); in a home reablement trial, benefit appeared only in a post hoc subgroup with mild dementia (Jeon et al., 2025); after hip fracture, data for people with dementia come only from subgroups of trials, low to very low certainty, with in-hospital enhanced care possibly reducing delirium (OR 0.04, low) (Smith et al., 2020)."
      pmids: ["30879470", "39824599", "32031676"]
      vat:
        reaches: harm
        person: not_shown
        person_confidence: very_low
        cost: reduced
        accompanied: unmeasured
        carers: measured
        equity: unstratified
        note: "Goal attainment gains were in mild to moderate dementia, a home reablement trial missed its primary outcome with benefit only in a post hoc mild subgroup, and after hip fracture in-hospital enhanced care may reduce delirium and geriatrician-led care may shorten stay (both low certainty); no source reports a person-judged outcome for moderate to severe dementia."
        falsifier: "A trial of rehabilitation in people with moderate to severe dementia finding no difference in function, goal attainment or delirium against usual care."
sources:
  - authors: "Dyer SM, Crotty M, Fairhall N, et al."
    title: "A critical review of the long-term disability outcomes following hip fracture"
    container: "BMC Geriatrics"
    year: 2016
    detail: "16(1):158"
    pmid: "27590604"
    doi: "10.1186/s12877-016-0332-0"
  - authors: "Martino R, Foley N, Bhogal S, et al."
    title: "Dysphagia after stroke: incidence, diagnosis, and pulmonary complications"
    container: "Stroke"
    year: 2005
    detail: "36(12):2756-63"
    pmid: "16269630"
    doi: "10.1161/01.STR.0000190056.76543.eb"
  - authors: "Flowers HL, Skoretz SA, Silver FL, et al."
    title: "Poststroke Aphasia Frequency, Recovery, and Outcomes: A Systematic Review and Meta-Analysis"
    container: "Archives of Physical Medicine and Rehabilitation"
    year: 2016
    detail: "97(12):2188-2201.e8"
    pmid: "27063364"
    doi: "10.1016/j.apmr.2016.03.006"
  - authors: "Petermann-Rocha F, Balntzi V, Gray SR, et al."
    title: "Global prevalence of sarcopenia and severe sarcopenia: a systematic review and meta-analysis"
    container: "Journal of Cachexia, Sarcopenia and Muscle"
    year: 2021
    detail: "13(1):86-99"
    pmid: "34816624"
    doi: "10.1002/jcsm.12783"
  - authors: "Bernhardt J, Dewey H, Thrift A, et al."
    title: "Inactive and alone: physical activity within the first 14 days of acute stroke unit care"
    container: "Stroke"
    year: 2004
    detail: "35(4):1005-9"
    pmid: "14988574"
    doi: "10.1161/01.STR.0000120727.40792.40"
  - authors: "Bray BD, Smith CJ, Cloud GC, et al."
    title: "The association between delays in screening for and assessing dysphagia after acute stroke, and the risk of stroke-associated pneumonia"
    container: "Journal of Neurology, Neurosurgery, and Psychiatry"
    year: 2016
    detail: "88(1):25-30"
    pmid: "27298147"
    doi: "10.1136/jnnp-2016-313356"
  - authors: "Langhorne P, Ramachandra S"
    title: "Organised inpatient (stroke unit) care for stroke: network meta-analysis"
    container: "Cochrane Database of Systematic Reviews"
    year: 2020
    detail: "4(4):CD000197"
    pmid: "32324916"
    doi: "10.1002/14651858.CD000197.pub4"
  - authors: "Langhorne P, Baylan S"
    title: "Early supported discharge services for people with acute stroke"
    container: "Cochrane Database of Systematic Reviews"
    year: 2017
    detail: "7(7):CD000443"
    pmid: "28703869"
    doi: "10.1002/14651858.CD000443.pub4"
  - authors: "Handoll HH, Cameron ID, Mak JC, et al."
    title: "Multidisciplinary rehabilitation for older people with hip fractures"
    container: "Cochrane Database of Systematic Reviews"
    year: 2021
    detail: "11(11):CD007125"
    pmid: "34766330"
    doi: "10.1002/14651858.CD007125.pub3"
  - authors: "Sherrington C, Fairhall NJ, Wallbank GK, et al."
    title: "Exercise for preventing falls in older people living in the community"
    container: "Cochrane Database of Systematic Reviews"
    year: 2019
    detail: "1(1):CD012424"
    pmid: "30703272"
    doi: "10.1002/14651858.CD012424.pub2"
  - authors: "Dyer SM, Kwok WS, Suen J, et al."
    title: "Interventions for preventing falls in older people in care facilities"
    container: "Cochrane Database of Systematic Reviews"
    year: 2025
    detail: "8(8):CD016064"
    pmid: "40832852"
    doi: "10.1002/14651858.CD016064"
  - authors: "McLennan C, Dyer SM, Kwok WS, et al."
    title: "Interventions for preventing falls in older people in hospitals"
    container: "Cochrane Database of Systematic Reviews"
    year: 2026
    detail: "5(5):CD016065"
    pmid: "42084046"
    doi: "10.1002/14651858.CD016065"
  - authors: "McCarthy B, Casey D, Devane D, et al."
    title: "Pulmonary rehabilitation for chronic obstructive pulmonary disease"
    container: "Cochrane Database of Systematic Reviews"
    year: 2015
    detail: "2015(2):CD003793"
    pmid: "25705944"
    doi: "10.1002/14651858.CD003793.pub3"
  - authors: "Puhan MA, Gimeno-Santos E, Cates CJ, et al."
    title: "Pulmonary rehabilitation following exacerbations of chronic obstructive pulmonary disease"
    container: "Cochrane Database of Systematic Reviews"
    year: 2016
    detail: "12(12):CD005305"
    pmid: "27930803"
    doi: "10.1002/14651858.CD005305.pub4"
  - authors: "Legg L, Drummond A, Leonardi-Bee J, et al."
    title: "Occupational therapy for patients with problems in personal activities of daily living after stroke: systematic review of randomised trials"
    container: "BMJ"
    year: 2007
    detail: "335(7626):922"
    pmid: "17901469"
    doi: "10.1136/bmj.39343.466863.55"
  - authors: "Brady MC, Kelly H, Godwin J, et al."
    title: "Speech and language therapy for aphasia following stroke"
    container: "Cochrane Database of Systematic Reviews"
    year: 2016
    detail: "2016(6):CD000425"
    pmid: "27245310"
    doi: "10.1002/14651858.CD000425.pub4"
  - authors: "Wilkinson G, Everton LF, Bath PM, et al."
    title: "Swallowing therapy for dysphagia in acute and subacute stroke"
    container: "Cochrane Database of Systematic Reviews"
    year: 2026
    detail: "8(8):CD000323"
    pmid: "42573047"
    doi: "10.1002/14651858.CD000323.pub4"
  - authors: "Bernabei R, Landi F, Calvani R, et al."
    title: "Multicomponent intervention to prevent mobility disability in frail older adults: randomised controlled trial (SPRINTT project)"
    container: "BMJ"
    year: 2022
    detail: "377:e068788"
    pmid: "35545258"
    doi: "10.1136/bmj-2021-068788"
  - authors: "Högstedt K, Grooten WJA, Flink M, et al."
    title: "The components and effects of home rehabilitation on activities of daily living and physical performance of community dwelling older people with low physical performance - a systematic review and meta-analysis of randomized controlled trials"
    container: "BMC Geriatrics"
    year: 2026
    detail: "26(1)"
    pmid: "42380867"
    doi: "10.1186/s12877-026-07887-9"
  - authors: "Clare L, Kudlicka A, Oyebode JR, et al."
    title: "Goal-oriented cognitive rehabilitation for early-stage Alzheimer's and related dementias: the GREAT RCT"
    container: "Health Technology Assessment"
    year: 2019
    detail: "23(10):1-242"
    pmid: "30879470"
    doi: "10.3310/hta23100"
  - authors: "AVERT Trial Collaboration group"
    title: "Efficacy and safety of very early mobilisation within 24 h of stroke onset (AVERT): a randomised controlled trial"
    container: "Lancet"
    year: 2015
    detail: "386(9988):46-55"
    pmid: "25892679"
    doi: "10.1016/S0140-6736(15)60690-0"
  - authors: "Hartley P, Keating JL, Jeffs KJ, et al."
    title: "Exercise for acutely hospitalised older medical patients"
    container: "Cochrane Database of Systematic Reviews"
    year: 2022
    detail: "11(11):CD005955"
    pmid: "36355032"
    doi: "10.1002/14651858.CD005955.pub3"
  - authors: "Martínez-Velilla N, Casas-Herrero A, Zambom-Ferraresi F, et al."
    title: "Effect of Exercise Intervention on Functional Decline in Very Elderly Patients During Acute Hospitalization: A Randomized Clinical Trial"
    container: "JAMA Internal Medicine"
    year: 2019
    detail: "179(1):28-36"
    pmid: "30419096"
    doi: "10.1001/jamainternmed.2018.4869"
  - authors: "McIsaac DI, Lee S, Fergusson D, et al."
    title: "Home-Based Prehabilitation for Older Surgical Patients With Frailty: A Randomized Clinical Trial"
    container: "JAMA Surgery"
    year: 2026
    detail: "161(2):113-123"
    pmid: "41335421"
    doi: "10.1001/jamasurg.2025.5288"
  - authors: "Lang CE, Strube MJ, Bland MD, et al."
    title: "Dose response of task-specific upper limb training in people at least 6 months poststroke: A phase II, single-blind, randomized, controlled trial"
    container: "Annals of Neurology"
    year: 2016
    detail: "80(3):342-54"
    pmid: "27447365"
    doi: "10.1002/ana.24734"
  - authors: "Abu Saydah H, Turabi R, Sackley C, et al."
    title: "Stroke Survivor's Satisfaction and Experience with Rehabilitation Services: A Qualitative Systematic Review"
    container: "Journal of Clinical Medicine"
    year: 2023
    detail: "12(16)"
    pmid: "37629455"
    doi: "10.3390/jcm12165413"
  - authors: "Lafiatoglou P, Ellis-Hill C, Gouva M, et al."
    title: "A systematic review of the qualitative literature on older individuals' experiences of care and well-being during physical rehabilitation for acquired brain injury"
    container: "Journal of Advanced Nursing"
    year: 2021
    detail: "78(2):377-394"
    pmid: "34397112"
    doi: "10.1111/jan.15016"
  - authors: "Sandlund M, Skelton DA, Pohl P, et al."
    title: "Gender perspectives on views and preferences of older people on exercise to prevent falls: a systematic mixed studies review"
    container: "BMC Geriatrics"
    year: 2017
    detail: "17(1):58"
    pmid: "28212622"
    doi: "10.1186/s12877-017-0451-2"
  - authors: "Denham AMJ, Wynne O, Baker AL, et al."
    title: "The long-term unmet needs of informal carers of stroke survivors at home: a systematic review of qualitative and quantitative studies"
    container: "Disability and Rehabilitation"
    year: 2020
    detail: "44(1):1-12"
    pmid: "32393074"
    doi: "10.1080/09638288.2020.1756470"
  - authors: "Zou W, Zhou W, Li J, et al."
    title: "Exploring family caregivers' experiences of caring for stroke survivors: A systematic review and meta-synthesis"
    container: "Geriatric Nursing"
    year: 2026
    detail: "73:104320"
    pmid: "42696967"
    doi: "10.1016/j.gerinurse.2026.104320"
  - authors: "Lohse KR, Lang CE, Boyd LA"
    title: "Is more better? Using metadata to explore dose-response relationships in stroke rehabilitation"
    container: "Stroke"
    year: 2014
    detail: "45(7):2053-8"
    pmid: "24867924"
    doi: "10.1161/STROKEAHA.114.004695"
  - authors: "Cochrane A, Furlong M, McGilloway S, et al."
    title: "Time-limited home-care reablement services for maintaining and improving the functional independence of older adults"
    container: "Cochrane Database of Systematic Reviews"
    year: 2016
    detail: "10(10):CD010825"
    pmid: "27726122"
    doi: "10.1002/14651858.CD010825.pub2"
  - authors: "Tuntland H, Aaslund MK, Espehaug B, et al."
    title: "Reablement in community-dwelling older adults: a randomised controlled trial"
    container: "BMC Geriatrics"
    year: 2015
    detail: "15:145"
    pmid: "26537789"
    doi: "10.1186/s12877-015-0142-9"
  - authors: "Hattori S, Yoshida T, Okumura Y, et al."
    title: "Effects of Reablement on the Independence of Community-Dwelling Older Adults with Mild Disability: A Randomized Controlled Trial"
    container: "International Journal of Environmental Research and Public Health"
    year: 2019
    detail: "16(20)"
    pmid: "31627337"
    doi: "10.3390/ijerph16203954"
  - authors: "Gustafsson LK, Söderman M, Johansson C, et al."
    title: "Interprofessional homebased reablement intervention for older adults in Sweden: a randomized controlled trial"
    container: "BMC Geriatrics"
    year: 2025
    detail: "25(1):242"
    pmid: "40211212"
    doi: "10.1186/s12877-025-05886-w"
  - authors: "Jeon YH, Simpson J, Fethney J, et al."
    title: "Effectiveness of the Interdisciplinary Home-bAsed Reablement Programme (I-HARP) on improving functional independence of people living with dementia: a multicentre, pragmatic, randomised, open-label, controlled trial"
    container: "Journal of Neurology, Neurosurgery, and Psychiatry"
    year: 2025
    detail: "96(7):705-715"
    pmid: "39824599"
    doi: "10.1136/jnnp-2024-334514"
  - authors: "Lewin G, Allan J, Patterson C, et al."
    title: "A comparison of the home-care and healthcare service use and costs of older Australians randomised to receive a restorative or a conventional home-care service"
    container: "Health & Social Care in the Community"
    year: 2014
    detail: "22(3):328-36"
    pmid: "24438385"
    doi: "10.1111/hsc.12092"
  - authors: "National Institute for Health and Care Excellence"
    title: "Intermediate care including reablement (NG74)"
    container: "NICE"
    year: 2017
    url: "https://www.nice.org.uk/guidance/ng74"
  - authors: "National Institute for Health and Care Excellence"
    title: "Stroke rehabilitation in adults (NG236)"
    container: "NICE"
    year: 2023
    url: "https://www.nice.org.uk/guidance/ng236"
  - authors: "Eltringham SA, Kilner K, Gee M, et al."
    title: "Impact of Dysphagia Assessment and Management on Risk of Stroke-Associated Pneumonia: A Systematic Review"
    container: "Cerebrovascular diseases (Basel, Switzerland)"
    year: 2018
    detail: "46(3-4):99-107"
    pmid: "30199856"
    doi: "10.1159/000492730"
  - authors: "Eltringham SA, Bray BD, Smith CJ, et al."
    title: "Are Differences in Dysphagia Assessment, Oral Care Provision, or Nasogastric Tube Insertion Associated with Stroke-Associated Pneumonia? A Nationwide Survey Linked to National Stroke Registry Data"
    container: "Cerebrovascular diseases (Basel, Switzerland)"
    year: 2022
    detail: "51(3):365-372"
    pmid: "34915473"
    doi: "10.1159/000519903"
  - authors: "Luo D, Qin X, Yan J, et al."
    title: "The effectiveness of exercise on physical and cognitive function in older adults with pre-frailty or frailty: A systematic review and meta-analysis"
    container: "Archives of gerontology and geriatrics"
    year: 2027
    detail: "152:106440"
    pmid: "42858639"
    doi: "10.1016/j.archger.2026.106440"
  - authors: "Prescott M, Collinson M, Hall AJ, et al."
    title: "Home-based extended rehabilitation for older people with frailty (HERO): a multicentre randomised controlled trial with health economic analysis and process evaluation"
    container: "Health technology assessment (Winchester, England)"
    year: 2026
    detail: "30(4):1-40"
    pmid: "41557460"
    doi: "10.3310/GJAC1602"
  - authors: "Bennett C, Allen F, Hodge S, et al."
    title: "An investigation of Reablement or restorative homecare interventions and outcome effects: A systematic review of randomised control trials"
    container: "Health & social care in the community"
    year: 2022
    detail: "30(6):e6586-e6600"
    pmid: "36461163"
    doi: "10.1111/hsc.14108"
  - authors: "Buma LE, Vluggen S, Zwakhalen S, et al."
    title: "Effects on clients' daily functioning and common features of reablement interventions: a systematic literature review"
    container: "European journal of ageing"
    year: 2022
    detail: "19(4):903-929"
    pmid: "36506663"
    doi: "10.1007/s10433-022-00693-3"
  - authors: "Legg L, Gladman J, Drummond A, et al."
    title: "A systematic review of the evidence on home care reablement services"
    container: "Clinical rehabilitation"
    year: 2016
    detail: "30(8):741-9"
    pmid: "26374423"
    doi: "10.1177/0269215515603220"
  - authors: "Bernhardt J, Churilov L, Ellery F, et al."
    title: "Prespecified dose-response analysis for A Very Early Rehabilitation Trial (AVERT)"
    container: "Neurology"
    year: 2016
    detail: "86(23):2138-45"
    pmid: "26888985"
    doi: "10.1212/WNL.0000000000002459"
  - authors: "Benali M, Biersteker EJM, van den Helder J, et al."
    title: "Resistance Training to Failure Improves Strength and Performance in Frail Older Adults Regardless of Intensity"
    container: "Journal of cachexia, sarcopenia and muscle"
    year: 2026
    detail: "17(6)"
    pmid: "43095819"
    doi: "10.1002/jcsm.70445"
  - authors: "Latham NK, Harris BA, Bean JF, et al."
    title: "Effect of a home-based exercise program on functional recovery following rehabilitation after hip fracture: a randomized clinical trial"
    container: "JAMA"
    year: 2014
    detail: "311(7):700-8"
    pmid: "24549550"
    doi: "10.1001/jama.2014.469"
  - authors: "Smith TO, Gilbert AW, Sreekanta A, et al."
    title: "Enhanced rehabilitation and care models for adults with dementia following hip fracture surgery"
    container: "The Cochrane database of systematic reviews"
    year: 2020
    detail: "2(2):CD010569"
    pmid: "32031676"
    doi: "10.1002/14651858.CD010569.pub3"
---

## The standing claim

Value in therapies is what a person can do afterwards. The best-evidenced lever in this domain is not any single therapy but how the work is organised: a coordinated multidisciplinary team, in a stroke unit, an early supported discharge service or after a hip fracture, leaves more people alive, independent and at home. Specific therapies add smaller, firmer gains: exercise against falls, pulmonary rehabilitation in COPD, focused occupational therapy and speech and language therapy after stroke. What the evidence does not support is the idea that more therapy, sooner, is always better: a high dose within a day of stroke made outcomes worse, and extra exercise in hospital barely changes daily living. And reablement, which national guidance makes the first option for people being considered for home care, rests on evidence that is very uncertain and points both ways.

## How function is lost, and what comes back

After a hip fracture, only four to six in ten people regain the mobility and everyday abilities they had, most of the recovery that will happen comes within six months, and one to two in ten move into a care home (Dyer et al., 2016). After a stroke, between a third and three quarters have difficulty swallowing, depending on how carefully it is looked for, which is associated with about three times the risk of pneumonia (Martino et al., 2005); about a third have aphasia, which goes with more deaths in hospital, more disability and fewer returns home (Flowers et al., 2016). Sarcopenia affects between one in ten and one in four people over 60, depending on the definition (Petermann-Rocha et al., 2021). These are graded **moderate**: frequencies from cohorts, consistent in direction, with ranges driven by how things are measured.

## What the setting does

In five metropolitan stroke units, patients spent more than half the therapeutic day resting in bed and were alone for most of it, with an eighth of the day in activity that could aid recovery (Bernhardt et al., 2004). Delay itself carries a measured cost in one place: across 63,650 patients in the national stroke registry for England and Wales, the longest delays to a specialist swallowing assessment went with twice the odds of pneumonia, rising about one percentage point for each day's delay (Bray et al., 2016). That is observational, with a dose–response, and sicker patients may be assessed later, so it is graded **low**. The harm of inactivity in hospital for older people is set out on the acute frailty page ([D01](/domain/d01/)).

## What the evidence settles

**The team is the intervention.** Organised stroke unit care, a coordinated multidisciplinary team, leaves two more survivors, six more people living at home and six more living independently in every hundred, with no longer stays (Langhorne et al., 2020). Early supported discharge after stroke, for selected people with moderate disability, shortens the hospital stay by about six days and reduces death or dependency (OR 0.80) and death or institutional care (OR 0.75), without changing deaths (Langhorne et al., 2017). After hip fracture surgery, inpatient rehabilitation by a physician-supervised multidisciplinary team probably reduces death or a move into a care home (RR 0.88; 25 treated to prevent one) (Handoll et al., 2021). All three are **moderate** on the reviews' own GRADE.

**Specific therapies add smaller gains.** Exercise, especially balance and functional training, cuts falls in older people living in the community by about a quarter, at **high** certainty (Sherrington et al., 2019). In care homes, exercise and tailored multifactorial programmes reduce falls, but the benefit of exercise disappears when it stops, at high certainty (Dyer et al., 2025); in hospitals, exercise has no clear effect on falls (McLennan et al., 2026). Pulmonary rehabilitation improves breathlessness and walking distance in COPD, and after an exacerbation it improves quality of life at high certainty (McCarthy et al., 2015; Puhan et al., 2016), in trial populations with a mean age of 62. After stroke, occupational therapy focused on self-care spares about one person in nine a poor outcome (Legg et al., 2007), and speech and language therapy improves functional communication (SMD 0.28), with some indication that higher intensity helps more, confounded by dropout (Brady et al., 2016). Swallowing therapies after stroke may help, but the evidence is mostly low or very low certainty (Wilkinson et al., 2026).

**In frailty and dementia, the gains are real but smaller and narrower.** In SPRINTT, 1,519 people aged 70 or over with physical frailty and sarcopenia, physical activity with nutritional counselling cut mobility disability in those with the lowest physical performance (46.8% against 52.7%; HR 0.78), but not in those with higher performance (Bernabei et al., 2022). Home rehabilitation built on activity or exercise improves basic self-care a little (SMD 0.29 for activity-based programmes, moderate) (Högstedt et al., 2026). Goal-directed cognitive rehabilitation, delivered at home mostly by occupational therapists to 475 people with mild to moderate dementia who had a carer, produced large gains in the goals people chose, sustained at nine months, with no difference in quality of life, mood or cognition (Clare et al., 2019). The person's own goal moved and the standard measures did not, which is itself a finding about what is measured.

**More and sooner is not the same as better.** AVERT, 2,104 patients in 56 stroke units, found that very early, frequent, high-dose mobilisation within 24 hours of a stroke made a good recovery less likely (46% against 50%) (AVERT Trial Collaboration, 2015). In older medical inpatients, exercise in hospital may make little difference to independence at discharge (Barthel +1.8 against a minimal important difference of 11; low certainty) (Hartley et al., 2022), though one single-centre trial in people with a mean age of 87 reversed the loss usual care produced (Martínez-Velilla et al., 2019). Before surgery, home-based prehabilitation for 847 older people with frailty did not improve disability or complications (McIsaac et al., 2026). And a randomised dose trial of upper-limb practice after stroke found no dose–response (Lang et al., 2016).

## What people say

Stroke survivors judge rehabilitation by their relationship with the professionals, how the service is delivered, how much say they have, their expectations, and their culture (Abu Saydah et al., 2023). Older people in rehabilitation after brain injury describe a changing identity and body, a gap between expecting to return to normal and the reality of going home, and service deficiencies and health disparities that squeeze out their part in setting goals (Lafiatoglou et al., 2021). Older people keep up falls-prevention exercise when it is supported, sociable and visibly useful (Sandlund et al., 2017), and family carers of stroke survivors carry a heavy burden with long-term unmet needs (Denham et al., 2020; Zou et al., 2026). The point for the domain is that the outcome people describe, getting back to their own life on their own terms, is closer to goal attainment than to any score the services report.

## What the NHS asks, and what it measures

NICE's two guidelines, read at source for this assessment, set expectations that run ahead of the trials. NG74 (2017) says to offer reablement as a first option to people being considered for home care where it could improve their independence, to start bed-based intermediate care within two days of referral and to be able to start a crisis response within two hours. NG236 (2023) asks for needs-based rehabilitation after stroke of at least three hours a day on at least five days a week across physiotherapy, occupational therapy and speech and language therapy. The evidence for that figure is indirect: more scheduled motor therapy goes with more improvement across trials not matched for dose (Lohse et al., 2014), but no trial tests three hours against less, a dose trial found no gradient, and the one large test of "more and sooner" was harmful. NHS England's Urgent Community Response two-hour standard could not be read at source for this assessment, because its pages returned nothing, so its threshold is not stated here.

**What is measured is flow and time, not function.** The standards read here count how quickly services respond and how much therapy is scheduled. None found asks what a person can do after community rehabilitation, and the absence is stated as what it is: none found in the sources searched, not proof that none exists.

## The reablement question

Reablement is time-limited, goal-directed home care meant to restore independence rather than substitute for it. Its trial evidence is very uncertain and mixed. The Cochrane review of two trials found function may be slightly better at nine to twelve months, at very low certainty (Cochrane et al., 2016). A small Norwegian trial found better self-rated activity performance (Tuntland et al., 2015), and a Japanese trial of 375 people with mild disability, stopped early, found more people independent of long-term care services (11.1% against 3.8%) (Hattori et al., 2019). Against them, a Swedish trial of 237 people found no difference from usual care (Gustafsson et al., 2025), an Australian trial in dementia missed its primary outcome (Jeon et al., 2025), and a 2026 meta-analysis found no significant effect of reablement-based programmes on chosen daily tasks (Högstedt et al., 2026). The Western Australian trial that found fewer care hours and lower costs (Lewin et al., 2014) is the economic case, and Cochrane rates it very low. Nothing shows reablement harms; nothing shows reliably that it works. NICE's first-option recommendation rests on more than the trials currently show.

## What good looks like, chosen on outcomes

We define good by what people can do afterwards, and choose exemplars on evidence that a model moves it, not on reputation.

**The exemplar is a model: coordinated multidisciplinary rehabilitation, organised as a team.** Stroke unit care and early supported discharge are the configurations with moderate-certainty evidence on the outcome that matters, being alive, independent and at home, and hip fracture rehabilitation follows the same pattern. They are NHS-native already; the question is coverage and the coordinated team, not importation.

**Abroad, the comparators tested are reablement services, and they do not settle it.** Western Australia's restorative home care saved care hours in one trial, which Cochrane rates very low (Lewin et al., 2014); Sweden's intensive home reablement showed no difference from usual care (Gustafsson et al., 2025). Neither is a system that has shown better function at scale. Treating reablement's international spread as proof would be the exchange-value error this publication guards against.

## Through the lenses

The measure is **use value**, what the person can actually do afterwards, not the count of therapy contacts or minutes scheduled. McGilchrist's whole-person attention has a measurable correlate here: the coordinated team, not the sum of separate disciplines, is what the trials reward, and the outcome people name in GREAT, their own goal, moved when the standard scales did not. Cross-domain, rehabilitation is the active defence against the deconditioning that decides acute frailty outcomes ([D01](/domain/d01/)), and the rehabilitation that lets people near the end of life spend their time where they choose ([D03](/domain/d03/)).

{{< vat-profile "domain" "D04" >}}

## Confidence and limits

The team-based evidence is moderate and largely from stroke and hip fracture. Pulmonary rehabilitation trials enrol people younger than the frail older population. The dose evidence is indirect and contested. Reablement's evidence is very low certainty and mixed. The Urgent Community Response standard and the national stroke audit's reports could not be read at source.

## What we are watching

Whether community rehabilitation acquires outcome standards rather than only flow and time targets; whether reablement produces trial evidence to match its first-option status; whether the three-hour stroke therapy expectation is tested, not only staffed; and whether exercise programmes in care homes are sustained, since the trials show their benefit stops when they do.
