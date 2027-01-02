import pytest

from evaluation.answer_evaluator import evaluate_answer


@pytest.mark.parametrize(
    "response, expected, status, predicted",
    [
        ("25 + 35 = 60", 60, "correct", 60),
        ("25 + 35 = 61", 60, "incorrect", 61),
        ("18 - 7 = 11", 11, "correct", 11),
        ("18 - 7 = 12", 11, "incorrect", 12),
        ("12 * 5 = 60", 60, "correct", 60),
        ("12 * 5 = 61", 60, "incorrect", 61),
        ("60 / 5 = 12", 12, "correct", 12),
        ("60 / 5 = 13", 12, "incorrect", 13),
        ("-5 - -3 = -2", -2, "correct", -2),
    ],
)
def test_arithmetic_equation_extraction(response, expected, status, predicted):
    result = evaluate_answer(response, expected)
    assert result["status"] == status
    assert result["predicted_answer"] == predicted


@pytest.mark.parametrize(
    "response, expected, status, predicted",
    [
        (
            "59 + 57 = 116\n116 * 8 = 928\n" "Final answer:\n\\boxed{928}",
            928,
            "correct",
            928,
        ),
        ("Final answer: 60\nFinal answer: 65", 60, "unresolved", None),
        ("18 - 7 = 11", 11, "correct", 11),
        ("First, 59 + 57 = 116. Then 116 * 8 = 928.", 928, "unresolved", None),
        ("The calculation gives 110.\nFinal answer:", 110, "unresolved", None),
        (
            "The result of subtracting 23 from 60 is:\n" "<Final answer>: 37",
            37,
            "correct",
            37,
        ),
        (
            "Therefore, the final answer to the given problem is:\n" "\\boxed{15}",
            15,
            "correct",
            15,
        ),
        (
            "The calculation 124 + 44 results in the final answer of 168.",
            168,
            "correct",
            168,
        ),
        ("Therefore, the final result is <number> = 123.", 123, "correct", 123),
    ],
)
def test_audit_regression_cases(response, expected, status, predicted):
    result = evaluate_answer(response, expected)
    assert result["status"] == status
    assert result["predicted_answer"] == predicted
