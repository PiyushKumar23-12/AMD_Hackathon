import os

FIREWORKS_API_KEY = os.environ["FIREWORKS_API_KEY"]
FIREWORKS_BASE_URL = os.environ["FIREWORKS_BASE_URL"]

ALLOWED_MODELS = [
    model.strip()
    for model in os.environ["ALLOWED_MODELS"].split(",")
]

INPUT_FILE = "/input/tasks.json"
OUTPUT_FILE = "/output/results.json"