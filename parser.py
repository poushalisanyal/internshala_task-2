import json
import re


def clean_json(raw_response):
    """
    Removes markdown formatting from Gemini responses.
    """

    raw_response = raw_response.strip()

    raw_response = raw_response.replace("```json", "")
    raw_response = raw_response.replace("```", "")

    return raw_response.strip()


def extract_json(raw_response):
    """
    Extract the JSON object even if extra text exists.
    """

    match = re.search(r"\{.*\}", raw_response, re.DOTALL)

    if match:
        return match.group()

    return raw_response


def parse_verdict(raw_response):
    """
    Safely parse the judge response.
    """

    try:

        cleaned = clean_json(raw_response)

        cleaned = extract_json(cleaned)

        verdict = json.loads(cleaned)

        return verdict

    except json.JSONDecodeError:

        return {
            "correctness": {
                "score": 0,
                "reason": "Invalid JSON"
            },
            "faithfulness": {
                "score": 0,
                "reason": "Invalid JSON"
            },
            "completeness": {
                "score": 0,
                "reason": "Invalid JSON"
            },
            "instruction_following": {
                "score": 0,
                "reason": "Invalid JSON"
            },
            "tone": {
                "score": 0,
                "reason": "Invalid JSON"
            },
            "overall": 0,
            "overall_reason": "Failed to parse judge response."
        }

    except Exception as e:

        return {
            "correctness": {
                "score": 0,
                "reason": str(e)
            },
            "faithfulness": {
                "score": 0,
                "reason": str(e)
            },
            "completeness": {
                "score": 0,
                "reason": str(e)
            },
            "instruction_following": {
                "score": 0,
                "reason": str(e)
            },
            "tone": {
                "score": 0,
                "reason": str(e)
            },
            "overall": 0,
            "overall_reason": str(e)
        }