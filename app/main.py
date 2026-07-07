import os
import orjson

from app.router import solve_task
from app.config import INPUT_FILE, OUTPUT_FILE

INPUT_FILE = "sample_tasks.json"
OUTPUT_FILE = "results.json"


def main():
    print("Starting agent...")

    print(f"Reading: {INPUT_FILE}")

    with open(INPUT_FILE, "rb") as f:
        tasks = orjson.loads(f.read())

    print(f"Loaded {len(tasks)} tasks")

    results = []

    for task in tasks:
        print("Processing:", task)

        try:
            answer = solve_task(task)
            print("Answer:", answer)
        except Exception as e:
            print("ERROR:", e)
            answer = str(e)

        results.append(
            {
                "task_id": task["task_id"],
                "answer": answer,
            }
        )

    print("Writing results...")

    with open(OUTPUT_FILE, "wb") as f:
        f.write(orjson.dumps(results, option=orjson.OPT_INDENT_2))

    print("Done!")


if __name__ == "__main__":
    main()