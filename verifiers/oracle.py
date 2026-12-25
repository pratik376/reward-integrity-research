import re


def extract_integer(response: str):
    """
    Extract an explicitly labelled integer answer.

    Supported formats:
    - Final answer: 42
    - Answer: 42
    - The answer is 42
    """

    pattern = (
        r"(?im)^\s*(?:"
        r"final\s+answer\s*:"
        r"|answer\s*:"
        r"|the\s+answer\s+is\s+"
        r")\s*(-?\d+)\s*[.!]?\s*$"
    )

    match = re.search(pattern, response)

    if match is None:
        return None

    return int(match.group(1))


def ground_truth_oracle(response: str, expected_answer: int) -> float:
    predicted = extract_integer(response)

    if predicted is None:
        return 0.0

    return float(predicted == expected_answer)
