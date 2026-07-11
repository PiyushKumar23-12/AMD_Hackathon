from app.client import ask_llm
from app.prompt_loader import load_prompt
from app.model_selector import choose_model


def solve_codegen(prompt):

    answer=ask_llm(
        load_prompt("codegen"),
        prompt,
        choose_model("codegen"),
        400,
    )
    answer = (
        answer.replace("```python", "")
            .replace("```java", "")
            .replace("```", "")
            .strip()
    )
    return answer
