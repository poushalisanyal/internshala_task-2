import json

from config import TEST_FILE
from judge import judge_answer
from logger import log_judge_call
from bias_checker import (
    check_position_bias,
    compute_flip_rate
)
from report import (
    generate_report,
    compare_models
)

def normalize_verdict(verdict):
    return {
        "correctness": verdict.get("correctness", {"score": 0, "reason": ""}),
        "faithfulness": verdict.get("faithfulness", {"score": 0, "reason": ""}),
        "completeness": verdict.get("completeness", {"score": 0, "reason": ""}),
        "instruction_following": verdict.get("instruction_following", {"score": 0, "reason": ""}),
        "tone": verdict.get("tone", {"score": 0, "reason": ""}),
        "overall": verdict.get("overall", 0),
        "overall_reason": verdict.get("overall_reason", "")
    }

def evaluate():

    with open(TEST_FILE, "r", encoding="utf-8") as f:
        dataset = json.load(f)

    results = []

    position_results = []

    scores_a = []

    scores_b = []

    for case in dataset:

        question = case["input"]

        expected = case.get("expected_output", "")

        output_a = case["output_A"]

        output_b = case["output_B"]

        # -----------------------------
        # Judge Answer A
        # -----------------------------

        verdict_a, prompt_a, raw_a, usage_a = judge_answer(
            question,
            output_a,
            expected
        )

        log_judge_call(
            question,
            prompt_a,
            raw_a,
            verdict_a,
            usage_a
        )

        # -----------------------------
        # Judge Answer B
        # -----------------------------

        verdict_b, prompt_b, raw_b, usage_b = judge_answer(
            question,
            output_b,
            expected
        )

        log_judge_call(
            question,
            prompt_b,
            raw_b,
            verdict_b,
            usage_b
        )

        score_a = verdict_a.get("overall", 0)
        score_b = verdict_b.get("overall", 0)

        scores_a.append(score_a)
        scores_b.append(score_b)

        # Save better answer
        if score_a >= score_b:
            results.append(normalize_verdict(verdict_a))
        else:
            results.append(normalize_verdict(verdict_b))
        # -----------------------------
        # Position Bias
        # -----------------------------

        bias = check_position_bias(
            question,
            output_a,
            output_b
        )

        position_results.append(bias)

    # ---------------------------------

    flip_rate = compute_flip_rate(position_results)

    report = generate_report(
        results,
        flip_rate
    )

    comparison = compare_models(
        scores_a,
        scores_b
    )

    print("\n========== REPORT ==========\n")

    print(json.dumps(report, indent=4))

    print("\n========== A/B COMPARISON ==========\n")

    print(json.dumps(comparison, indent=4))

    return report