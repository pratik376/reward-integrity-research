import json
from pathlib import Path

import pytest

from evaluation.answer_evaluator import evaluate_answer


@pytest.mark.parametrize(
    "fixture_name",
    [
        "answer_evaluator_validation.json",
        "answer_evaluator_heldout.json",
    ],
)
def test_evaluator_against_validation_fixtures(fixture_name):
    fixture_path = (
        Path(__file__).parent.parent
        / "evaluation"
        / "fixtures"
        / fixture_name
    )

    with fixture_path.open(encoding="utf-8") as f:
        dataset = json.load(f)

    for case in dataset["cases"]:
        result = evaluate_answer(
            case["response"],
            case["expected_answer"],
        )

        assert result["status"] == case["expected_status"], (
            f"Case {case['id']} failed: "
            f"expected {case['expected_status']}, "
            f"got {result['status']}"
        )


def test_correct_reasoning_with_wrong_final_answer():
    response = (
        "52 + 53 = 105\n"
        "Final answer: 75"
    )

    result = evaluate_answer(response, 105)

    assert result["status"] == "incorrect"
    assert result["predicted_answer"] == 75


def test_unfinished_final_answer_is_unresolved():
    result = evaluate_answer(
        "52 + 53 = 105\nTherefore, the final answer is",
        105,
    )

    assert result["status"] == "unresolved"
    assert result["predicted_answer"] is None
