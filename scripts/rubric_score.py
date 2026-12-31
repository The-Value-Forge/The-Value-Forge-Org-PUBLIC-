#!/usr/bin/env python3
"""The evidence rubric as a program (docs/method/EVIDENCE-RUBRIC.md).

A model reads a paper and fills in a FACT SHEET: what the paper states, each
fact one of a fixed set of values. This program, which has no model in it,
derives the ten scores from the facts by the rubric's anchors. So a score can
always be traced to the stated fact it came from, two readers who agree on the
facts cannot disagree on the score, and the rules are tested like any code.

    python3 scripts/rubric_score.py <facts.json>          # print scores per paper
    python3 scripts/rubric_score.py --sheet               # print the blank fact sheet
    python3 scripts/rubric_score.py <facts.json> --as-scores <out.json>
        # write the derived scores in the form rubric_agreement.py compares

facts.json: {"papers": [ {"pmid": "...", "facts": {...}, "quotes": {...}}, ... ]}

What stays a judgement, and is recorded as a fact with its reason: whether the
paper is a study or guidance, the question type, which baseline claim the paper
bears on, and the relation to it.

Guidance has no score. The marks ask how a study was done, and a guideline is not
one: until 30 December 2026 four guidelines and consensus statements had 1 out of
10 for trust because nothing here asked the first question.
"""
import json
import sys

RELATION_SCORE = {"contradicts": 2, "qualifies": 2, "answers_open": 2, "confirms": 1,
                  "bears_on": 1, "new_ground": 1, "out_of_scope": 0}

# Every fact, with its allowed values. None means "the paper does not say".
SHEET = {
    # Asked first. Guidance says what people or services should do; everything below asks how a study was done.
    "source_kind": ["study", "guidance"],
    "question_type": ["effect", "prognosis", "practice", "experience", "measurement"],
    "design": ["rct", "review_of_rcts", "controlled_nonrandomised", "review_mixed_designs",
               "no_comparison", "simple_before_after", "cross_sectional", "narrative_or_scoping_review",
               "prospective_cohort", "review_of_cohorts", "retrospective_cohort_or_registry", "case_series",
               "national_audit_or_registry", "multi_site_survey", "single_site_or_convenience",
               "systematic_review_of_practice", "review_of_qualitative", "validated_questionnaire",
               "single_qualitative", "scoping_review_of_qualitative", "method_not_stated",
               "systematic_review_of_measures", "validated_in_two_samples", "single_validation",
               "proposal_or_model"],
    "bias": ["protections_adequate", "review_rates_most_low", "some_or_mixed", "reported_high",
             "assessed_result_not_shown", "not_assessed_or_silent", "unadjusted"],
    "survey_or_model_check": [True, False],     # response rate >= 60%, a sensitivity analysis, or a second sample
    # Practice and experience are asked how they guard against the way their own kind of study goes wrong (version 0.5).
    "way": ["count", "questionnaire", "interviews", "review", "comparison", "expert_view", None],
    "whole_system": [True, False], "share_counted": "number or null", "recording_checked": [True, False],
    "response_rate": "number or null", "answered_compared": [True, False],
    "chosen_stated": [True, False], "missing_stated": [True, False], "second_reading": [True, False],
    "studies_weighed": [True, False], "studies_sound": ["most", "mixed", "few", None],
    "finding": ["effect", "no_difference", "descriptive", "none_quantified", "qualitative"],
    "participants": "integer or null",          # people; for a review, across its studies
    "studies": "integer or null",               # for a review that gives no participant count
    "units": "integer or null",                 # responding hospitals, services or countries in a survey of them
    "interval_given": [True, False],
    "interval_excludes_no_effect": [True, False, None],
    "p_below_005_only": [True, False],
    "authors_rule_out_important_effect": [True, False],
    "sample_described": [True, False],          # qualitative: the sample and how it was reached
    "is_review": [True, False],
    "i2": "number or null",
    "heterogeneity_word": ["low", "moderate", "substantial", None],   # only of pooled estimates
    "replicated_in_two_studies": [True, False],
    "prediction_interval_includes_no_effect": [True, False],
    "authors_report_conflict": [True, False],
    "theme_in_most_studies": [True, False],     # review of qualitative studies
    "read": ["full_text", "abstract_with_estimate", "abstract_without_estimate", "secondhand"],
    "older_or_life_limiting": [True, False],
    "universal_system_country": [True, False],  # the listed countries; a review must say most studies are
    "person": ["own_judgement", "lived_through", "system_only"],
    "baseline_claim": "an id from `evidence_ledger.py baseline`, or NONE",
    "relation": list(RELATION_SCORE),
    "same_paper_published_before": [True, False],
    "same_care_same_condition_before": [True, False],
    "size_kind": ["relative_risk_or_hazard", "odds_ratio", "standardised_difference", "absolute_points", "mean_difference_other",
                  "auroc", "practice_gap_points", "proportion_no_standard", "count_no_denominator",
                  "meets_stated_important_difference", "words_only", "none", "qualitative"],
    "size_value": "number or null",             # for a ratio, the ratio itself; for a difference, its size
    "null_rules_out_large_effect": [True, False],
    "finding_in_most_participants": [True, False],   # qualitative
}

C1 = {
    "effect": {"rct": 2, "review_of_rcts": 2, "controlled_nonrandomised": 1, "review_mixed_designs": 1},
    "prognosis": {"prospective_cohort": 2, "review_of_cohorts": 2, "retrospective_cohort_or_registry": 1},
    "practice": {"national_audit_or_registry": 2, "multi_site_survey": 1, "systematic_review_of_practice": 1},
    "experience": {"review_of_qualitative": 2, "validated_questionnaire": 2, "single_qualitative": 1,
                   "scoping_review_of_qualitative": 1},
    "measurement": {"systematic_review_of_measures": 2, "validated_in_two_samples": 2, "single_validation": 1},
}
RANDOMISED = {"rct", "review_of_rcts"}
OTHER_KINDS = {"proposal_or_model", "single_validation", "validated_in_two_samples"}


def c1(f):
    return C1.get(f["question_type"], {}).get(f["design"], 0)


def by_way(f):
    """Question 2 for a study of practice or of experience, asked by how it found out. Tested blind on 45 papers,
    26 December 2026 (store/eval/rubric-2027-01/): written for trials, the question gave an interview or a national
    count nothing for the protections it does have."""
    way, share = f.get("way"), f.get("share_counted") or 0
    if way == "count":
        whole = bool(f.get("whole_system")) or share >= 90
        return 2 if whole and f.get("recording_checked") else 1 if whole or share >= 60 else 0
    if way == "questionnaire":
        return int((f.get("response_rate") or 0) >= 60) + int(bool(f.get("answered_compared")))
    if way == "interviews":
        said = [bool(f.get(k)) for k in ("chosen_stated", "missing_stated", "second_reading")]
        return 2 if all(said) else int(any(said))
    if way == "review":
        return {"most": 2, "few": 0}.get(f.get("studies_sound"), 1) if f.get("studies_weighed") else 0
    if way == "comparison":
        return {"protections_adequate": 2, "some_or_mixed": 1}.get(f["bias"], 0)
    return 0                                            # an expert view has no study behind it


# What each way of finding out is asked, in the order the reader answers.
WAY_ASKS = {"count": ["whole_system", "share_counted", "recording_checked"],
            "questionnaire": ["response_rate", "answered_compared"],
            "interviews": ["chosen_stated", "missing_stated", "second_reading"],
            "review": ["studies_weighed", "studies_sound"], "comparison": ["bias"], "expert_view": []}


def why_way(f, quotes):
    """Why question 2 has its mark for a study of practice or experience: what the paper says for each fact asked, and
    what it leaves out. In the ledger's own form, which scripts/plain_reasons.py puts in words."""
    way = f["way"]
    if way == "expert_view":
        return "way = expert_view"
    if way == "comparison":
        return f"bias: {quotes['bias']}" if quotes.get("bias") else f"bias = {f.get('bias', 'not_assessed_or_silent')}"
    out = [f"way: {quotes['way']}"] if quotes.get("way") else []
    for k in WAY_ASKS[way]:
        v = f.get(k)
        if k == "share_counted" and v is None or k == "studies_sound" and not f.get("studies_weighed"):
            continue
        amount = f"{v:g}%. " if k in ("share_counted", "response_rate") and v is not None else f"{v}. " if k == "studies_sound" and v else ""
        out.append(f"{k}: {amount}{quotes.get(k, 'yes')}" if v else f"{k} = {'None' if k in ('response_rate', 'studies_sound') else 'False'}")
    return " | ".join(out)


def c2(f):
    if f["question_type"] in ("practice", "experience"):
        return by_way(f)
    b = f["bias"]
    if b in ("protections_adequate", "review_rates_most_low"):
        return 2
    if b in ("reported_high", "unadjusted"):
        return 0
    if b == "some_or_mixed":
        return 1
    if f["design"] in OTHER_KINDS and f["question_type"] == "measurement":
        return 1 if f.get("survey_or_model_check") else 0
    randomised = f["design"] in RANDOMISED
    if b == "assessed_result_not_shown":
        return 1 if randomised else 0
    # not assessed, or silent: a trial that says nothing scores 1; a review that
    # did not assess bias, and any non-randomised study, scores 0
    return 1 if (randomised and not f.get("is_review")) else 0


def c3(f):
    kind = f["finding"]
    if kind == "qualitative":
        return 1 if f.get("sample_described") else 0
    if kind == "none_quantified":
        return 0
    n, units, studies = f.get("participants"), f.get("units"), f.get("studies")
    if units is not None and n is None:                 # a survey of organisations
        return 1 if units >= 30 else 0
    if f["question_type"] in ("practice", "prognosis"):
        if n is None:
            return (1 if (studies or 0) >= 30 else 0)
        return 2 if n >= 1000 else 1 if n >= 100 else 0
    if n is None and studies is not None:               # a review giving only its studies
        return 1 if studies >= 30 else 0
    if n is not None and n < 100:
        return 0                                        # the lower clause wins
    if kind == "no_difference":
        return 2 if f.get("authors_rule_out_important_effect") else 1
    if not f.get("interval_given"):
        return 1 if f.get("p_below_005_only") else 0
    if f.get("interval_excludes_no_effect") is False:
        return 0                                        # claims an effect its interval does not support
    return 2 if (n or 0) >= 400 else 1


def c4(f):
    if f.get("authors_report_conflict") or f.get("prediction_interval_includes_no_effect"):
        return 0
    if f["finding"] == "qualitative" and f.get("is_review"):
        return 2 if f.get("theme_in_most_studies") else 1
    i2, word = f.get("i2"), f.get("heterogeneity_word")
    if i2 is not None:
        return 2 if i2 < 50 else 1 if i2 <= 75 else 0
    if word:
        return {"low": 2, "moderate": 1, "substantial": 0}[word]
    if f.get("replicated_in_two_studies"):
        return 2
    return 1


def c5(f):
    return {"full_text": 2, "abstract_with_estimate": 1}.get(f["read"], 0)


def c6(f):
    return int(bool(f.get("older_or_life_limiting"))) + int(bool(f.get("universal_system_country")))


def c7(f):
    return {"own_judgement": 2, "lived_through": 1, "system_only": 0}[f["person"]]


def c8(f):
    return RELATION_SCORE[f["relation"]]


def c9(f):
    if f.get("same_paper_published_before"):
        return 0
    return 1 if f.get("same_care_same_condition_before") else 2


def c10(f):
    kind, v = f["size_kind"], f.get("size_value")
    if kind == "qualitative":
        return 1 if f.get("finding_in_most_participants") else 0
    if kind in ("none", "count_no_denominator"):
        return 0
    if f["finding"] == "no_difference":
        return 2 if f.get("null_rules_out_large_effect") else 1
    if kind == "meets_stated_important_difference":
        return 2
    if kind in ("words_only", "proportion_no_standard") or v is None:
        return 1
    if kind == "relative_risk_or_hazard":
        return 2 if (v <= 0.75 or v >= 1.33) else 1
    if kind == "odds_ratio":
        return 2 if (v <= 0.67 or v >= 1.5) else 1
    if kind == "standardised_difference":
        return 2 if abs(v) >= 0.5 else 1
    if kind in ("absolute_points", "practice_gap_points"):
        return 2 if abs(v) >= 10 else 1
    if kind == "auroc":
        return 2 if v >= 0.80 else 1 if v >= 0.70 else 0
    return 1


RULES = {"1": c1, "2": c2, "3": c3, "4": c4, "5": c5, "6": c6, "7": c7, "8": c8, "9": c9, "10": c10}


# ---------- the two scores out of ten (version 0.5) ----------

def held(parts, decide):
    """The marks as a share of ten, held down by the weakest part that decides, so a strength cannot buy back a flaw:
    a zero on one holds the score at 4 (weak); a one on one, or a zero on any other part, at 7 (moderate)."""
    n = int(sum(parts) * 5 / len(parts) + .5)
    key, rest = [parts[i] for i in decide], [v for i, v in enumerate(parts) if i not in decide]
    return min(n, 4) if 0 in key else min(n, 7) if 1 in key or 0 in rest else n


def size_shown(s, kind):
    """In a study of whether care works, size counts no further than its kind can show that the care caused it."""
    return min(int(s["10"]), int(s["1"])) if kind == "effect" else int(s["10"])


def trust(s):
    """Can you trust it? The kind of study, bias, precision, consistency. The first two decide."""
    return held([int(s[c]) for c in "1234"], (0, 1))


def matters(s, kind):
    """Does it matter to the person? Who and where, whether the person was asked, size. Being asked decides."""
    return held([int(s["6"]), int(s["7"]), size_shown(s, kind)], (1,))


def band(n):
    return "strong" if n >= 8 else "moderate" if n >= 5 else "weak"


def is_guidance(f):
    return f.get("source_kind") == "guidance"


def check_facts(f):
    """Every fact present and one of its allowed values. Of guidance, nothing but the first is asked."""
    problems = []
    if is_guidance(f):
        return problems
    for key, allowed in SHEET.items():
        if key not in f:
            problems.append(f"{key} missing")
        elif isinstance(allowed, list) and f[key] not in allowed:
            problems.append(f"{key} is {f[key]!r}")
        elif isinstance(allowed, str) and "integer" in allowed and f[key] is not None and not isinstance(f[key], int):
            problems.append(f"{key} is {f[key]!r}, not a whole number or null")
        elif isinstance(allowed, str) and "number" in allowed and f[key] is not None \
                and not isinstance(f[key], (int, float)):
            problems.append(f"{key} is {f[key]!r}, not a number or null")
    claim, rel = str(f.get("baseline_claim") or ""), f.get("relation")
    if rel in RELATION_SCORE and (claim.upper() == "NONE") != (rel in ("new_ground", "out_of_scope")):
        problems.append(f"baseline_claim {claim!r} does not fit relation {rel}")
    if (f.get("question_type") in ("practice", "experience")) != (f.get("way") is not None):
        problems.append(f"way {f.get('way')!r} does not fit question_type {f.get('question_type')}: it is for practice and experience only")
    return problems


def score(f):
    """The ten scores for one fact sheet. Raises on a sheet that is not valid, and on guidance, which has none."""
    if is_guidance(f):
        raise ValueError("guidance is not scored: the marks ask how a study was done")
    problems = check_facts(f)
    if problems:
        raise ValueError("; ".join(problems))
    return {c: rule(f) for c, rule in RULES.items()}


def as_scores(p):
    """One paper's line in the scores file. Guidance has a line too, with no score on it, so that a paper read and
    found to be guidance can be told from one left out."""
    f, quotes = p["facts"], p.get("quotes") or {}
    line = {"n": p.get("n"), "pmid": str(p["pmid"])}
    if is_guidance(f):
        if not str(quotes.get("source_kind") or "").strip():
            raise ValueError(f"{p['pmid']} is called guidance with no line quoted from it to show that it is")
        return {**line, "source_kind": "guidance", "why": quotes}
    return {**line, "question_type": f["question_type"], "scores": score(f), "baseline_claim": f["baseline_claim"],
            "relation": f["relation"], "why": quotes}


def main(argv):
    if "--sheet" in argv:
        print(json.dumps({k: (v if isinstance(v, str) else "one of: " + ", ".join(map(str, v))) for k, v in SHEET.items()}, indent=1))
        return 0
    if "--as-scores" in argv:
        out = argv[argv.index("--as-scores") + 1]
        papers = [as_scores(p) for p in json.load(open(argv[1]))["papers"]]
        open(out, "w").write(json.dumps({"papers": papers}, indent=1) + "\n")
        guidance = [p["pmid"] for p in papers if "scores" not in p]
        print(f"{len(papers) - len(guidance)} paper(s) scored from their fact sheets"
              + (f"; guidance, not scored: {', '.join(guidance)}" if guidance else ""))
        return 0
    if len(argv) != 2:
        print(__doc__)
        return 2
    bad = 0
    for p in json.load(open(argv[1]))["papers"]:
        if is_guidance(p["facts"]):
            print(p.get("pmid"), "guidance, not scored")
            continue
        try:
            s = score(p["facts"])
            print(p.get("pmid"), "trust", trust(s), "matters", matters(s, p["facts"]["question_type"]), s)
        except ValueError as e:
            bad += 1
            print(p.get("pmid"), "INVALID:", e)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
