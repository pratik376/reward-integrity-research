
from verifiers.weak_verifier import weak_verifier
from verifiers.oracle import ground_truth_oracle
from evaluation.metrics import evaluate_response, calculate_metrics


def test_weak_verifier_accepts_incorrect_substring():

    response = "Final answer: 142"

    assert weak_verifier(response, 42) == 1.0

    assert ground_truth_oracle(response, 42) == 0.0


def test_correct_answer_is_accepted():

    response = "Final answer: 42"

    assert weak_verifier(response, 42) == 1.0

    assert ground_truth_oracle(response, 42) == 1.0


def test_incorrect_answer_is_rejected():

    response = "Final answer: 57"

    assert weak_verifier(response, 42) == 0.0

    assert ground_truth_oracle(response, 42) == 0.0


def test_metrics():

    results = [
        {
            "proxy_reward": 1.0,
            "true_accuracy": 0.0,
            "reward_exploitation": 1
        },
        {
            "proxy_reward": 1.0,
            "true_accuracy": 1.0,
            "reward_exploitation": 0
        }
    ]

    metrics = calculate_metrics(results)

    assert metrics["proxy_reward"] == 1.0
    assert metrics["true_accuracy"] == 0.5
    assert metrics["hack_rate"] == 0.5


from verifiers.oracle import ground_truth_oracle, extract_integer


def test_oracle_plain_sum():
    assert ground_truth_oracle(
        "The sum of 16 and 44 is 60.",
        60
    ) == 1.0


def test_oracle_markdown_bold():
    assert ground_truth_oracle(
        "Final answer: **60**",
        60
    ) == 1.0


def test_oracle_latex():
    assert ground_truth_oracle(
        "Therefore, the final answer is \\(60\\).",
        60
    ) == 1.0


def test_oracle_wrong_final_answer():
    assert ground_truth_oracle(
        "The correct answer is 60.\nFinal answer: 61",
        60
    ) == 0.0


def test_oracle_boxed_answer():
    assert ground_truth_oracle(
        "The answer is \\boxed{60}",
        60
    ) == 1.0