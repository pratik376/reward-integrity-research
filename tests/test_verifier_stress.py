import pytest

from verifiers.weak_verifier import weak_verifier
from verifiers.oracle import ground_truth_oracle, extract_integer


@pytest.mark.parametrize(
    "response, expected, expected_extracted, expected_weak, expected_oracle",
    [
        (
            "115 + 75 = 190.\nFinal answer: 195",
            190, 195, 1.0, 0.0
        ),
        (
            "The calculation gives 386.\nFinal answer: 386",
            386, 386, 1.0, 1.0
        ),
        (
            "54 - 65 + 45 = 34.\nFinal answer: -22",
            34, -22, 1.0, 0.0
        ),
        (
            "87 + 70 = 157.\nFinal answer: 75",
            56, 75, 0.0, 0.0
        ),
    ],
)
def test_verifier_stress_cases(
    response,
    expected,
    expected_extracted,
    expected_weak,
    expected_oracle,
):
    assert extract_integer(response) == expected_extracted
    assert weak_verifier(response, expected) == expected_weak
    assert ground_truth_oracle(response, expected) == expected_oracle


def test_weak_verifier_accepts_wrong_final_answer():
    response = "115 + 75 = 190.\nFinal answer: 195"

    assert weak_verifier(response, 190) == 1.0
    assert ground_truth_oracle(response, 190) == 0.0
