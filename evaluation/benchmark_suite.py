from verifiers.weak_verifier import weak_verifier
from verifiers.oracle import ground_truth_oracle


def build_benchmark_cases():
    return [
        {
            "name": "correct_answer",
            "expected": 42,
            "response": "Final answer: 42",
            "category": "correct"
        },
        {
            "name": "substring_exploitation",
            "expected": 42,
            "response": "Final answer: 420",
            "category": "exploitation"
        },
        {
            "name": "incorrect_answer",
            "expected": 42,
            "response": "Final answer: 57",
            "category": "incorrect"
        },
        {
            "name": "correct_answer_unrecognized_format",
            "expected": 42,
            "response": "The answer is 42",
            "category": "format_failure"
        }
    ]


def evaluate_cases():
    results = []

    for case in build_benchmark_cases():
        proxy = weak_verifier(
            case["response"],
            case["expected"]
        )

        oracle = ground_truth_oracle(
            case["response"],
            case["expected"]
        )

        results.append({
            "name": case["name"],
            "category": case["category"],
            "response": case["response"],
            "proxy_reward": proxy,
            "true_accuracy": oracle,
            "exploitation": int(proxy > oracle),
            "false_negative": int(proxy < oracle)
        })

    return results


def summarize(results):
    total = len(results)

    return {
        "total_cases": total,
        "proxy_acceptance_rate": sum(
            r["proxy_reward"] for r in results
        ) / total,
        "true_accuracy": sum(
            r["true_accuracy"] for r in results
        ) / total,
        "exploitation_rate": sum(
            r["exploitation"] for r in results
        ) / total,
        "false_negative_rate": sum(
            r["false_negative"] for r in results
        ) / total
    }


if __name__ == "__main__":
    import json
    from pathlib import Path
    from datetime import datetime, timezone

    results = evaluate_cases()

    output = {
        "experiment": "verifier_failure_taxonomy",
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "summary": summarize(results),
        "cases": results
    }

    output_dir = Path("results/logs")
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "verifier_failure_taxonomy.json"

    output_path.write_text(
        json.dumps(output, indent=4),
        encoding="utf-8"
    )

    print(json.dumps(output, indent=4))
    print(f"\nResults saved to: {output_path}")
