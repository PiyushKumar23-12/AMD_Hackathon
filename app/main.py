import os
import orjson

from app.router import solve_task
from app.config import INPUT_FILE, OUTPUT_FILE


def main():
    print("Starting agent...")

    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)

    print(f"Reading tasks from: {INPUT_FILE}")

    with open(INPUT_FILE, "rb") as f:
        tasks = orjson.loads(f.read())

    if not isinstance(tasks, list):
        raise ValueError("Input must be a list of tasks.")


    results = []

    for task in tasks:
        task_id = task.get("task_id")
        prompt = task.get("prompt", "")


        try:
            answer = solve_task(task)
            answer = "" if answer is None else str(answer).strip()
        except Exception as e:
            answer = ""

        results.append(
            {
                "task_id": task_id,
                "answer": answer,
            }
        )

    print(f"Writing results to: {OUTPUT_FILE}")

    with open(OUTPUT_FILE, "wb") as f:
        f.write(
            orjson.dumps(
                results,
                option=orjson.OPT_INDENT_2,
            )
        )

    print("Submission completed successfully.")


if __name__ == "__main__":
    main()