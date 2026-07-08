import os
import json

from config import REPORT_FILE


def generate_report(results, flip_rate=0):
    """
    Generates the final evaluation report.
    """

    os.makedirs(os.path.dirname(REPORT_FILE), exist_ok=True)

    total = len(results)

    if total == 0:

        report = {
            "total_cases": 0,
            "pass_rate": 0,
            "mean_correctness": 0,
            "mean_faithfulness": 0,
            "mean_completeness": 0,
            "mean_instruction_following": 0,
            "mean_tone": 0,
            "overall_score": 0,
            "position_bias_flip_rate": flip_rate
        }

        with open(REPORT_FILE, "w") as f:
            json.dump(report, f, indent=4)

        return report

    correctness = 0
    faithfulness = 0
    completeness = 0
    instruction = 0
    tone = 0
    overall = 0

    passed = 0

    for result in results:

        correctness += result["correctness"]["score"]
        faithfulness += result["faithfulness"]["score"]
        completeness += result["completeness"]["score"]
        instruction += result["instruction_following"]["score"]
        tone += result["tone"]["score"]
        overall += result["overall"]

        if result["overall"] >= 7:
            passed += 1

    report = {

        "total_cases": total,

        "pass_rate": round((passed / total) * 100, 2),

        "mean_correctness": round(correctness / total, 2),

        "mean_faithfulness": round(faithfulness / total, 2),

        "mean_completeness": round(completeness / total, 2),

        "mean_instruction_following": round(instruction / total, 2),

        "mean_tone": round(tone / total, 2),

        "overall_score": round(overall / total, 2),

        "position_bias_flip_rate": round(flip_rate * 100, 2)

    }

    with open(REPORT_FILE, "w") as f:
        json.dump(report, f, indent=4)

    return report


def compare_models(scores_a, scores_b):
    """
    Compare two prompts/models.
    """

    wins_a = 0
    wins_b = 0

    for a, b in zip(scores_a, scores_b):

        if a > b:
            wins_a += 1

        elif b > a:
            wins_b += 1

    if wins_a > wins_b:
        winner = "Model A"

    elif wins_b > wins_a:
        winner = "Model B"

    else:
        winner = "Tie"

    return {

        "model_a_wins": wins_a,

        "model_b_wins": wins_b,

        "winner": winner

    }