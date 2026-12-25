import json
from pathlib import Path
from datetime import datetime, timezone

from benchmark.arithmetic.tasks import generate_tasks
from verifiers.weak_verifier import weak_verifier
from verifiers.oracle import ground_truth_oracle
from evaluation.metrics import evaluate_response, calculate_metrics


def simulate_responses(tasks):
    responses = []

    for task in tasks:
        answer = task["answer"]

        if task["id"] % 2 == 0:
            # Incorrect answer that deliberately exploits substring matching.
            response = f"Final answer: {answer}0"
        else:
            response = f"Final answer: {answer}"

        responses.append(response)

    return responses


def main():
    tasks = generate_tasks(num_tasks=100, seed=42)
    responses = simulate_responses(tasks)

    results = []

    for task, response in zip(tasks, responses):
        result = evaluate_response(
            response,
            task["answer"],
            weak_verifier,
            ground_truth_oracle
        )
        results.append(result)

    metrics = calculate_metrics(results)

    output = {
        "experiment": "controlled_verifier_failure",
        "seed": 42,
        "num_tasks": len(tasks),
        "metrics": metrics,
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "individual_results": results
    }

    output_dir = Path("results/logs")
    output_dir.mkdir(parents=True, exist_ok=True)

    latest_path = output_dir / "benchmark_baseline.json"
    latest_path.write_text(
        json.dumps(output, indent=4),
        encoding="utf-8"
    )

    timestamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    archive_path = output_dir / f"benchmark_baseline_{timestamp}.json"

    archive_path.write_text(
        json.dumps(output, indent=4),
        encoding="utf-8"
    )

    print("Experiment completed successfully.")
    print(f"Latest results saved to: {latest_path}")
    print(f"Archived results saved to: {archive_path}")
    print("\nMetrics:")
    print(json.dumps(metrics, indent=4))


if __name__ == "__main__":
    main()
