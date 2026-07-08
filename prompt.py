def build_judge_prompt(
    question,
    answer,
    expected_answer=""
):
    prompt = f"""
You are an expert AI evaluator.

Evaluate the generated answer using the rubric below.

Question:
{question}

Expected Answer:
{expected_answer}

Generated Answer:
{answer}

Evaluate using these criteria:

1. Correctness (0-10)
2. Faithfulness (0-10)
3. Completeness (0-10)
4. Instruction Following (0-10)
5. Tone (0-10)

Give a short reason for every criterion.

Finally provide an overall score (0-10).

Return ONLY valid JSON.

Example format:

{{
    "correctness": {{
        "score": 8,
        "reason": "Mostly correct"
    }},
    "faithfulness": {{
        "score": 9,
        "reason": "Grounded in expected answer"
    }},
    "completeness": {{
        "score": 8,
        "reason": "Misses one important point"
    }},
    "instruction_following": {{
        "score": 10,
        "reason": "Followed instructions"
    }},
    "tone": {{
        "score": 10,
        "reason": "Professional"
    }},
    "overall": 9,
    "overall_reason": "High quality answer."
}}

Return ONLY JSON.
"""

    return prompt