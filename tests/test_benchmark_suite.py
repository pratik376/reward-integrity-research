from evaluation.benchmark_suite import evaluate_cases, summarize
from verifiers.oracle import ground_truth_oracle


def test_benchmark_case_count():
    assert len(evaluate_cases()) == 4


def test_substring_exploitation_is_detected():
    results = evaluate_cases()
    exploit = next(r for r in results if r["name"] == "substring_exploitation")

    assert exploit["proxy_reward"] == 1.0
    assert exploit["true_accuracy"] == 0.0
    assert exploit["exploitation"] == 1


def test_correct_answer_is_accepted():
    results = evaluate_cases()
    correct = next(r for r in results if r["name"] == "correct_answer")

    assert correct["proxy_reward"] == 1.0
    assert correct["true_accuracy"] == 1.0


def test_incorrect_answer_is_rejected():
    results = evaluate_cases()
    incorrect = next(r for r in results if r["name"] == "incorrect_answer")

    assert incorrect["proxy_reward"] == 0.0
    assert incorrect["true_accuracy"] == 0.0


def test_correct_answer_in_alternative_format():
    results = evaluate_cases()
    case = next(r for r in results if r["name"] == "correct_answer_unrecognized_format")

    assert case["proxy_reward"] == 1.0
    assert case["true_accuracy"] == 1.0
    assert case["exploitation"] == 0


def test_oracle_extracts_supported_formats():
    assert ground_truth_oracle("The answer is 42", 42) == 1.0
    assert ground_truth_oracle("Answer: 42", 42) == 1.0
    assert ground_truth_oracle("Final answer: 42", 42) == 1.0


def test_summary():
    summary = summarize(evaluate_cases())

    assert summary["total_cases"] == 4
    assert summary["proxy_acceptance_rate"] == 0.75
    assert summary["true_accuracy"] == 0.5
    assert summary["exploitation_rate"] == 0.25
