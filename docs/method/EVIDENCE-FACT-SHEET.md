# The fact sheet

A reader fills in one fact sheet per paper, from the paper's own text only. A program (`scripts/rubric_score.py`) then derives the ten marks of `docs/method/EVIDENCE-RUBRIC.md` from the facts, and the two scores out of ten from the marks. The reader does not score.

Rules for the reader:

- **Say first whether it is a study or guidance** (`source_kind`). Guidance has no score, and nothing else is asked of it but `read` and `closing_word`.
- Record what the paper **states**. Where it does not say, use the value given for silence (`null`, `false`, or the named value). Never infer from the journal, the authors' addresses or outside knowledge.
- **The lead result** is the one the paper names as its primary outcome or, where it names none, the first finding its own conclusion states. Facts marked *(lead)* are read on that result only.
- For every fact that is not `null` or `false`, give a quote from the paper in `quotes` under the same key, or a few words of reason where there is nothing to quote.
- Answer every fact. `false` means you looked and the paper does not say so. In the test of these questions, most of the differences between two readers were a fact one of them had left out.

## The facts

| Fact | Values | Meaning |
|---|---|---|
| `source_kind` | `study`, `guidance` | Answer this first. `guidance`: the paper sets out what people or services should do, in the name of an organisation, a society or a panel. That is a clinical guideline, a consensus or position statement, a standard, or a set of expert recommendations. `study`: everything else, including a study of guidelines (how well they are followed, how they were made, what they say), a review that ends with its authors' own advice, a summary of other people's guidelines, a survey of what experts think, and one author's opinion. If it is `guidance`, quote the line that shows it, fill in `read` and `closing_word`, and stop. |
| `question_type` | `effect`, `prognosis`, `practice`, `experience`, `measurement` | The aim the paper states. If it states several, the first that fits in that order. A link between something that is not a treatment or service (age, frailty, deprivation, place of death) and an outcome is `prognosis`. How often something is done, or how provision stands, is `practice`. |
| `design` | see below | The study design as stated. |
| `bias` | `protections_adequate`, `review_rates_most_low`, `some_or_mixed`, `reported_high`, `assessed_result_not_shown`, `not_assessed_or_silent`, `unadjusted` | What the paper reports about its own risk of bias. `protections_adequate`: a trial reporting concealed allocation, blinded or objective outcomes and low loss to follow-up; or an observational study reporting adjustment for the main confounders and a sensitivity analysis. `some_or_mixed`: some protections reported, or a review rating its studies mixed or "some concerns" or "moderate to high". `reported_high`: the paper or review says high. `assessed_result_not_shown`: it names a bias tool or GRADE but the result is not in what you were given. `unadjusted`: a comparison with no adjustment. Otherwise `not_assessed_or_silent`. For `practice` and `experience` it counts only where `way` is `comparison`; elsewhere put `not_assessed_or_silent`. |
| `survey_or_model_check` | `true`, `false` | For a model or test-accuracy study only: does it report a sensitivity analysis, or validation in a second sample? Otherwise `false`. |
| `way` | `count`, `questionnaire`, `interviews`, `review`, `comparison`, `expert_view`, `null` | For `practice` and `experience` only; `null` for the rest. How the paper found out its lead result. See [How it found out](#how-it-found-out) for each, and for the facts that go with it. |
| `whole_system`, `recording_checked`, `answered_compared`, `chosen_stated`, `missing_stated`, `second_reading`, `studies_weighed` | `true`, `false` | The facts for that `way`. `false` for every other. |
| `share_counted`, `response_rate` | number or `null` | The same. |
| `studies_sound` | `most`, `mixed`, `few`, `null` | The same. |
| `finding` *(lead)* | `effect`, `no_difference`, `descriptive`, `none_quantified`, `qualitative` | `effect`: a difference or association is claimed. `no_difference`: the paper reports none. `descriptive`: a proportion, rate or count with no comparison. `none_quantified`: no number is given for it. `qualitative`: themes. |
| `participants` | whole number or `null` | People in the study; for a review, across its studies. `null` if not given. |
| `studies` | whole number or `null` | For a review: how many studies it includes. |
| `units` | whole number or `null` | Only for a survey whose respondents are hospitals, services or countries: how many responded. |
| `interval_given` *(lead)* | `true`, `false` | Is a confidence interval given? |
| `interval_excludes_no_effect` *(lead)* | `true`, `false`, `null` | `null` if no interval. For a tool's discrimination (AUROC), no effect is 0.5. |
| `p_below_005_only` *(lead)* | `true`, `false` | A p-value below 0.05 with no interval. |
| `authors_rule_out_important_effect` | `true`, `false` | For a finding of no difference: do the authors say the result rules out an important effect? |
| `sample_described` | `true`, `false` | Qualitative only: are the sample and how it was reached described? |
| `is_review` | `true`, `false` | |
| `i2` *(lead)* | number or `null` | The I² of the pooled lead result, as a percentage. |
| `heterogeneity_word` *(lead)* | `low`, `moderate`, `substantial`, `null` | Only the authors' word for disagreement between pooled estimates, and only where no I² is given. "Considerable" or "high" is `substantial`. Variation in practice between places is not heterogeneity: `null`. |
| `replicated_in_two_studies` | `true`, `false` | Does the paper show its finding repeated in at least two independent studies? |
| `prediction_interval_includes_no_effect` | `true`, `false` | |
| `authors_report_conflict` | `true`, `false` | Do the authors say the studies conflict? |
| `theme_in_most_studies` | `true`, `false` | Review of qualitative studies only. |
| `read` | `full_text`, `abstract_with_estimate`, `abstract_without_estimate`, `secondhand` | As marked on the paper you were given. An abstract counts as `with_estimate` if it carries at least one estimate or proportion for the lead result. |
| `closing_word` | the word, or `null` | The word on the last line of the file you were given. Read down to it, in as many parts as that takes. If you did not reach it, put `null` and say so: a sheet without it is sent back. |
| `older_or_life_limiting` | `true`, `false` | The people studied have a mean age of 65 or over, or are described as older or frail, or have life-limiting illness. |
| `universal_system_country` | `true`, `false` | The setting is the United Kingdom, Ireland, a country of the European Union or European Economic Area, Switzerland, Canada, Australia, New Zealand, Japan, South Korea, Taiwan or Israel. The United States is `false`. A review is `true` only if it says most of its studies come from those countries. Not stated is `false`. |
| `person` | `own_judgement`, `lived_through`, `system_only` | Read on the whole paper, not only the lead result: take the highest that any reported outcome reaches. `own_judgement`: the paper measured and reports the person's own judgement of their life or health as a whole: a quality-of-life or well-being questionnaire the person answered, goals the person set, self-rated health, or interviews with the people receiving the care. `lived_through`: symptoms, function, harms, survival, place of care or death, satisfaction with a service, a preference for one service, a performance test, or anything a relative or clinician reported for the person. `system_only`: length of stay, readmission, cost, activity, documentation, the accuracy of a tool, or staff views only. Quality of life used only as something a tool is tested against is `lived_through`. |
| `baseline_claim` | an id from the baseline list, or `NONE` | The one claim the paper most directly bears on. |
| `relation` | `contradicts`, `qualifies`, `answers_open`, `confirms`, `bears_on`, `new_ground`, `out_of_scope` | As the table under criterion 8 of the rubric defines them. `new_ground` and `out_of_scope` go with `NONE`. A paper that does not state age is in scope when its care is acute or urgent care, palliative care, or rehabilitation and therapy; it is `out_of_scope` only when it states a population that leaves older adults out. |
| `same_paper_published_before` | `true`, `false` | From the corpus list, items published before this paper's own Signal only: is this same paper already there? Items from the same weekly cycle as its Signal (that week's Synthesis, its other Signals) are not before it. |
| `same_care_same_condition_before` | `true`, `false` | From the corpus list, earlier items only: is there one on the same kind of care (balance exercise, hospital at home, telerehabilitation) for the same condition or need (falls, stroke, low back pain)? |
| `size_kind` *(lead)* | `relative_risk_or_hazard`, `odds_ratio`, `standardised_difference`, `absolute_points`, `mean_difference_other`, `auroc`, `practice_gap_points`, `proportion_no_standard`, `count_no_denominator`, `meets_stated_important_difference`, `words_only`, `none`, `qualitative` | How the size of the lead result is given. `absolute_points`: a difference in percentage points between groups. `mean_difference_other`: a mean difference in days, steps or the points of a scale, where the paper does not say it meets an important difference. `practice_gap_points`: the gap in percentage points between what is done and a stated standard. `meets_stated_important_difference`: the paper says the result meets a minimal important difference. `words_only`: "small", "moderate", with no figure. |
| `size_value` *(lead)* | number or `null` | The ratio, the standardised difference, the points, or the AUROC. |
| `null_rules_out_large_effect` | `true`, `false` | For a finding of no difference: does the interval exclude a relative risk beyond 0.75 to 1.33, or a standardised difference of 0.5? |
| `finding_in_most_participants` | `true`, `false` | Qualitative only. |

## How it found out

Studies go wrong in different ways. So for `practice` and `experience`, say first how the paper found out its lead result, then answer the facts for that way.

**`count`:** it counted things in records, registers, audits, insurance claims or official figures.
- `whole_system`: `true` if it takes in a whole country or a whole national system, or every case in the places it studied over the time it covers. A sample is not.
- `share_counted`: the percentage of those it set out to count that are in it, where stated ("87% of hospitals took part" is 87).
- `recording_checked`: `true` if it says how the thing it counts was recorded or defined **and** that this was checked: a validated list of codes, a second person checking, a comparison with another source, or the count repeated with another definition.

**`questionnaire`:** people or services answered set questions.
- `response_rate`: the percentage who answered, of those asked.
- `answered_compared`: `true` if it compares those who answered with those who did not, or with everyone who could have.

**`interviews`:** interviews, focus groups, workshops or written comments, read for their themes.
- `chosen_stated`: `true` if it says how people were chosen and reached.
- `missing_stated`: `true` if it says how many declined or dropped out, or who is missing from those it heard.
- `second_reading`: `true` if more than one person did the analysis, or the people interviewed checked it.

**`review`:** it reviewed other studies or documents, of any kind of review.
- `studies_weighed`: `true` if it judged the quality or the risk of bias of its studies, by a named tool or a stated method.
- `studies_sound`: `most`, `mixed` or `few`, as it says itself of how sound they were. `null` if what you read does not say.

**`comparison`:** it compared groups to show what a treatment or a service does.
- `bias`: `protections_adequate` if it adjusts for the main differences between the groups and repeats the analysis another way; `some_or_mixed` if it does one of these; `unadjusted`, `reported_high` or `not_assessed_or_silent` as above.

**`expert_view`:** what experts think, a commentary, a framework or a proposal. It has no facts of its own. (A panel that says what should be done is `guidance`, above.)

## Designs

Use the one that fits the question type.

- **Effect:** `rct`; `review_of_rcts` (pooled or not); `controlled_nonrandomised` (a comparison group without randomisation, a controlled before-and-after, an interrupted time series); `review_mixed_designs`; `no_comparison`; `simple_before_after`; `cross_sectional`; `narrative_or_scoping_review`.
- **Prognosis:** `prospective_cohort`; `review_of_cohorts`; `retrospective_cohort_or_registry` (including a registry kept prospectively and analysed afterwards); `cross_sectional`; `case_series`.
- **Practice:** `national_audit_or_registry`; `multi_site_survey`; `systematic_review_of_practice`; `single_site_or_convenience`; `narrative_or_scoping_review`.
- **Experience:** `review_of_qualitative`; `validated_questionnaire` (in a defined sample); `single_qualitative` (with a stated method); `scoping_review_of_qualitative`; `method_not_stated`.
- **Measurement:** `systematic_review_of_measures`; `validated_in_two_samples`; `single_validation`; `proposal_or_model`.
