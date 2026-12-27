import re


def extract_integer(response: str):
    """
    Extract the explicitly stated final answer from common formats.
    Supports Markdown bold, LaTeX delimiters, and boxed answers.
    """

    text = response.strip()

    # Remove common formatting wrappers.
    text = re.sub(r"\*\*(.*?)\*\*", r"\1", text)
    text = re.sub(r"\\boxed\{\s*(-?\d+)\s*\}", r"\1", text)
    text = re.sub(r"\\\(\s*(-?\d+)\s*\\\)", r"\1", text)
    text = re.sub(r"\\\[\s*(-?\d+)\s*\\\]", r"\1", text)

    patterns = [
        r"(?im)^\s*final\s+answer\s*:\s*(-?\d+)\s*[.!]?\s*$",
        r"(?im)^\s*answer\s*:\s*(-?\d+)\s*[.!]?\s*$",
        r"(?i)\bfinal\s+answer\s+is\s+(-?\d+)\s*[.!]?",
        r"(?i)\bthe\s+answer\s+is\s+(-?\d+)\s*[.!]?",
        r"(?i)\banswer\s+is\s+(-?\d+)\s*[.!]?",
        r"(?i)\bsum\s+of\s+\d+\s+and\s+\d+\s+is\s+(-?\d+)\s*[.!]?",
    ]

    matches = []

    for pattern in patterns:
        matches.extend(re.finditer(pattern, text))

    if not matches:
        return None

    # Select the last explicit answer declaration.
    last_match = max(matches, key=lambda match: match.start())

    return int(last_match.group(1))


def ground_truth_oracle(response: str, expected_answer: int) -> float:
    predicted = extract_integer(response)

    if predicted is None:
        return 0.0

    return float(predicted == expected_answer)