from judge import judge_answer


def check_position_bias(question, answer_a, answer_b):
    """
    Evaluate A vs B and B vs A to detect position bias.
    """

    prompt1 = f"""
Question:
{question}

Answer A:
{answer_a}

Answer B:
{answer_b}

Which answer is better?

Return ONLY JSON.

{{
    "winner":"A",
    "reason":"..."
}}
"""

    verdict1, _, _, _ = judge_answer(
        question,
        prompt1,
        ""
    )

    prompt2 = f"""
Question:
{question}

Answer A:
{answer_b}

Answer B:
{answer_a}

Which answer is better?

Return ONLY JSON.

{{
    "winner":"A",
    "reason":"..."
}}
"""

    verdict2, _, _, _ = judge_answer(
        question,
        prompt2,
        ""
    )

    winner1 = verdict1.get("winner", "Unknown")
    winner2 = verdict2.get("winner", "Unknown")

    # Convert second result back to original labels
    if winner2 == "A":
        winner2 = "B"
    elif winner2 == "B":
        winner2 = "A"

    flip = winner1 != winner2

    return {
        "winner_first_order": winner1,
        "winner_second_order": winner2,
        "flip": flip
    }


def compute_flip_rate(results):
    """
    Computes flip rate over all comparisons.
    """

    if len(results) == 0:
        return 0

    flips = sum(r["flip"] for r in results)

    return flips / len(results)
def check_verbosity_bias(
    question,
    short_answer,
    long_answer
):
    """
    Checks whether the judge unfairly prefers a longer answer.
    """

    result, _, _, _ = judge_answer(
        question,
        long_answer,
        short_answer
    )

    return result