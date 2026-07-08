import os
import json
from datetime import datetime

from config import LOG_FILE


def initialize_log():
    """
    Creates the log file if it doesn't exist.
    """

    os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)

    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, "w") as f:
            json.dump([], f, indent=4)


def log_judge_call(
    question,
    prompt,
    raw_response,
    verdict,
    token_usage
):
    """
    Logs every judge API call.
    """

    initialize_log()

    with open(LOG_FILE, "r") as f:
        logs = json.load(f)

    logs.append({

        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),

        "question": question,

        "judge_prompt": prompt,

        "raw_response": raw_response,

        "parsed_verdict": verdict,

        "token_usage": token_usage

    })

    with open(LOG_FILE, "w") as f:
        json.dump(logs, f, indent=4)