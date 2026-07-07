from app.router import solve_task

tests = [
    {"task_id": "1", "prompt": "What is the capital of India?"},
    {"task_id": "2", "prompt": "5*7"},
    {"task_id": "3", "prompt": "Summarize: AI is transforming education."},
    {"task_id": "4", "prompt": "Sentiment: This product is amazing!"},
    {"task_id": "5", "prompt": "Extract entities: Satya Nadella is CEO of Microsoft."},
    {"task_id": "6", "prompt": "Write Python code to sort a list."},
    {"task_id": "7", "prompt": "Debug this code: print(y)"},
    {"task_id": "8", "prompt": "If all birds have wings and sparrows are birds, do sparrows have wings?"},
]

for test in tests:
    print("=" * 60)
    print(test["prompt"])
    print(solve_task(test))