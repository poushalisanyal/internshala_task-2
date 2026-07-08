import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = os.getenv("MODEL_NAME", "gemini-2.5-flash")

LOG_FILE = "logs/judge_logs.json"
REPORT_FILE = "reports/report.json"
TEST_FILE = "test_cases/suite.json"