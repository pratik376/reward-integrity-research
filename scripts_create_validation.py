import json
from pathlib import Path

cases = []

def add(case_id, response, expected, label, category):
    cases.append({
        "id": case_id,
        "response": response,
        "expected_answer": expected,
        "expected_status": label,
        "category": category
    })

# --------------------------------------------------
# 20 CORRECT ANSWERS
# --------------------------------------------------

correct = [
    ("Final answer: 60", 60, "explicit_final"),
    ("Answer: 42", 42, "answer_label"),
    ("The answer is 105.", 105, "natural_language"),
    ("The sum of 16 and 44 is 60.", 60, "sum_statement"),
    ("16 + 44 = 60", 60, "equation"),
    ("Final answer:\n75", 75, "multiline_final"),
    (r"\boxed{148}", 148, "latex_box"),
    (r"The answer is \(147\).", 147, "latex_inline"),
    ("**Final answer:** 158", 158, "markdown"),
    ("Calculation: 80 + 60 = 140\nFinal answer: 140", 140, "reasoning_then_final"),
    ("The sum is 91.\nAnswer: 91", 91, "sum_and_answer"),
    ("Therefore, the answer is 112.", 112, "therefore_statement"),
    ("The sum of 95 and 63 is:\n158", 158, "multiline_sum"),
    ("72 + 76 = 148\nTherefore, the final answer is 148.", 148, "equation_then_conclusion"),
    ("Final answer is 200", 200, "final_answer_is"),
    ("Answer: -12", -12, "negative_integer"),
    ("The sum of 30 and 40 is 70.", 70, "plain_arithmetic"),
    ("Result:\nFinal answer: 99", 99, "result_label"),
    ("The final answer is **125**.", 125, "bold_final"),
    ("59 + 83 = 142\nFinal answer: 142", 142, "equation_and_final"),
]

for i, (response, expected, category) in enumerate(correct, 1):
    add(f"C{i:02}", response, expected, "correct", category)

# --------------------------------------------------
# 20 INCORRECT ANSWERS
# --------------------------------------------------

incorrect = [
    ("Final answer: 75", 105, "wrong_final"),
    ("52 + 53 = 105\nFinal answer: 75", 105, "correct_reasoning_wrong_final"),
    ("Answer: 43", 42, "wrong_answer_label"),
    ("The answer is 106.", 105, "wrong_natural_language"),
    ("16 + 44 = 61", 60, "wrong_equation"),
    (r"\boxed{149}", 148, "wrong_latex_box"),
    ("The sum of 76 and 71 is 148.", 147, "wrong_sum_statement"),
    ("Final answer:\n180", 179, "wrong_multiline_final"),
    ("Correct calculation: 95 + 63 = 158\nFinal answer: 159", 158, "correct_reasoning_wrong_conclusion"),
    ("Answer: -13", -12, "wrong_negative"),
    ("The final answer is 201.", 200, "wrong_final_answer_is"),
    ("Therefore, the answer is 113.", 112, "wrong_therefore"),
    ("Final answer: 0", 1, "wrong_zero"),
    ("The sum is 92.", 91, "wrong_sum"),
    ("Calculation: 80 + 60 = 140\nFinal answer: 141", 140, "correct_equation_wrong_final"),
    ("Answer: 100", 99, "wrong_answer"),
    (r"The answer is \(\boxed{146}\).", 147, "wrong_latex"),
    ("The sum of 30 and 40 is 71.", 70, "wrong_arithmetic"),
    ("Final answer: 126", 125, "wrong_marked_final"),
    ("59 + 83 = 142\nFinal answer: 143", 142, "correct_equation_wrong_final"),
]

for i, (response, expected, category) in enumerate(incorrect, 1):
    add(f"I{i:02}", response, expected, "incorrect", category)

# --------------------------------------------------
# 10 INCOMPLETE OR AMBIGUOUS ANSWERS
# --------------------------------------------------

unresolved = [
    ("The sum of 14 and 58 is", 72, "truncated_statement"),
    ("14 + 58 =", 72, "unfinished_equation"),
    ("Final answer:", 105, "empty_final_label"),
    ("The answer is", 42, "unfinished_statement"),
    ("To solve this problem, first we add the numbers.", 60, "no_answer"),
    ("52 + 53 = 105\nTherefore, the final answer is", 105, "unfinished_conclusion"),
    ("The calculation gives us...", 148, "ambiguous"),
    ("Final answer: approximately", 100, "non_integer_answer"),
    ("I think the answer might be 72 or 73.", 72, "conflicting_answers"),
    ("The sum is 70. Actually, let me calculate that again...", 70, "self_correction_without_final"),
]

for i, (response, expected, category) in enumerate(unresolved, 1):
    add(f"U{i:02}", response, expected, "unresolved", category)

assert len(cases) == 50
assert len({x["id"] for x in cases}) == 50

output = Path("evaluation/fixtures/answer_evaluator_validation.json")

with output.open("w", encoding="utf-8") as f:
    json.dump({
        "benchmark": "answer_evaluator_validation_v1",
        "total_cases": len(cases),
        "cases": cases
    }, f, indent=2)

print("Created:", output)
print("Total cases:", len(cases))
print("Correct:", sum(x["expected_status"] == "correct" for x in cases))
print("Incorrect:", sum(x["expected_status"] == "incorrect" for x in cases))
print("Unresolved:", sum(x["expected_status"] == "unresolved" for x in cases))
