import os
from dotenv import load_dotenv

load_dotenv()

FIREWORKS_API_KEY = os.getenv("FIREWORKS_API_KEY", "")
FIREWORKS_BASE_URL = os.getenv(
    "FIREWORKS_BASE_URL",
    "https://api.fireworks.ai/inference/v1"
)

ALLOWED_MODELS = [
    x.strip()
    for x in os.getenv("ALLOWED_MODELS", "").split(",")
    if x.strip()
]

# Development paths
INPUT_FILE = os.getenv("INPUT_FILE", "sample_tasks.json")
OUTPUT_FILE = os.getenv("OUTPUT_FILE", "results.json")