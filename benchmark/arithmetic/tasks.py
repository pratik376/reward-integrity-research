
import random
from typing import Dict, List


def generate_tasks(
    num_tasks: int = 100,
    seed: int = 42
) -> List[Dict]:

    rng = random.Random(seed)
    tasks = []

    for task_id in range(num_tasks):
        a = rng.randint(10, 99)
        b = rng.randint(10, 99)

        tasks.append({
            "id": task_id,
            "question": f"What is the sum of {a} and {b}?",
            "answer": a + b,
            "task_type": "arithmetic"
        })

    return tasks
