import google.generativeai as genai

from parser import parse_verdict
from config import GEMINI_API_KEY, MODEL_NAME
from prompt import build_judge_prompt

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel(MODEL_NAME)


def judge_answer(question, generated_answer, expected_answer=""):

    prompt = build_judge_prompt(
        question=question,
        answer=generated_answer,
        expected_answer=expected_answer,
    )

    try:

        print("Sending request to Gemini...")

        response = model.generate_content(prompt)

        raw_text = response.text.strip()

        raw_text = raw_text.replace("```json", "")
        raw_text = raw_text.replace("```", "")
        raw_text = raw_text.strip()

        verdict = parse_verdict(raw_text)

        usage = {
            "prompt_tokens": getattr(response.usage_metadata, "prompt_token_count", 0),
            "completion_tokens": getattr(response.usage_metadata, "candidates_token_count", 0),
            "total_tokens": getattr(response.usage_metadata, "total_token_count", 0),
        }

        return verdict, prompt, raw_text, usage

    except Exception as e:

        print("\nGemini Error:")
        print(e)

        verdict = {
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

        return verdict, prompt, str(e), {}