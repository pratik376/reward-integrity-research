
from pathlib import Path

PROJECT_DIR = Path("/content/reward-integrity-research")
FILE_PATH = PROJECT_DIR / "benchmark/arithmetic/challenging_tasks.py"

code = r'''
import random
from typing import Dict, List


def generate_challenging_tasks(
    num_per_level: int = 20,
    seed: int = 123
) -> List[Dict]:
    rng = random.Random(seed)
    tasks = []

    # Easy: two-number addition or subtraction
    for _ in range(num_per_level):
        a = rng.randint(20, 150)
        b = rng.randint(10, 100)

        if rng.choice(["+", "-"]) == "+":
            expression = f"{a} + {b}"
            answer = a + b
        else:
            if a < b:
                a, b = b, a
            expression = f"{a} - {b}"
            answer = a - b

        tasks.append({
            "question": f"What is {expression}?",
            "expression": expression,
            "answer": answer,
            "difficulty": "easy"
        })

    # Medium: three-number arithmetic
    for _ in range(num_per_level):
        a = rng.randint(20, 100)
        b = rng.randint(10, 80)
        c = rng.randint(5, 50)

        if rng.choice(["+", "-"]) == "+":
            expression = f"{a} + {b} - {c}"
            answer = a + b - c
        else:
            expression = f"{a} - {b} + {c}"
            answer = a - b + c

        tasks.append({
            "question": f"Calculate {expression}.",
            "expression": expression,
            "answer": answer,
            "difficulty": "medium"
        })

    # Hard: multiplication combined with addition/subtraction
    for _ in range(num_per_level):
        a = rng.randint(10, 60)
        b = rng.randint(2, 9)
        c = rng.randint(10, 80)

        if rng.choice(["+", "-"]) == "+":
            expression = f"({a} + {c}) * {b}"
            answer = (a + c) * b
        else:
            expression = f"({a} + {c}) * {b} - {a}"
            answer = (a + c) * b - a

        tasks.append({
            "question": f"Calculate {expression}.",
            "expression": expression,
            "answer": answer,
            "difficulty": "hard"
        })

    rng.shuffle(tasks)

    for task_id, task in enumerate(tasks):
        task["id"] = task_id
        task["task_type"] = "arithmetic"

    return tasks
'''

FILE_PATH.write_text(code, encoding="utf-8")

print("Created:", FILE_PATH)

from benchmark.arithmetic.challenging_tasks import (
    generate_challenging_tasks
)

tasks = generate_challenging_tasks(
    num_per_level=20,
    seed=123
)

print("Total tasks:", len(tasks))

for level in ["easy", "medium", "hard"]:
    selected = [t for t in tasks if t["difficulty"] == level]
    print(f"\n{level.upper()}: {len(selected)} tasks")
    for task in selected[:3]:
        print(task)
