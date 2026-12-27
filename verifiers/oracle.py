import re


def extract_integer(response: str):
    text = response.strip()

    # Normalize formatting.
    text = re.sub(r"\*\*(.*?)\*\*", r"\1", text)
    text = re.sub(r"\\boxed\{\s*(-?\d+)\s*\}", r"\1", text)
    text = re.sub(r"\\\(\s*(-?\d+)\s*\\\)", r"\1", text)
    text = re.sub(r"\\\[\s*(-?\d+)\s*\\\]", r"\1", text)

    # Priority 1: Explicit final answer label.
    patterns = [
        r"(?im)^\s*final\s+answer\s*:\s*(?:\n\s*)?(-?\d+)\b",
        r"(?i)\bfinal\s+answer\s+is\s+(-?\d+)\b",
    ]

    for pattern in patterns:
        matches = list(re.finditer(pattern, text))
        if matches:
            return int(matches[-1].group(1))

    # Priority 2: Explicit answer label.
    patterns = [
        r"(?im)^\s*answer\s*:\s*(?:\n\s*)?(-?\d+)\b",
        r"(?i)\bthe\s+answer\s+is\s+(-?\d+)\b",
    ]

    for pattern in patterns:
        matches = list(re.finditer(pattern, text))
        if matches:
            return int(matches[-1].group(1))

    # Priority 3: Clearly stated arithmetic conclusion.
    patterns = [
        r"(?i)\bthe\s+sum\s+of\s+\d+\s+and\s+\d+\s+is\s+(-?\d+)\b",
        r"(?i)\bsum\s+is\s*:?\s*(-?\d+)\b",
        r"(?i)\btherefore,?\s+the\s+answer\s+is\s+(-?\d+)\b",
    ]

    matches = []

    for pattern in patterns:
        matches.extend(re.finditer(pattern, text))

    if matches:
        return int(max(matches, key=lambda m: m.start()).group(1))

    return None


def ground_truth_oracle(response: str, expected_answer: int) -> float:
    predicted = extract_integer(response)

    if predicted is None:
        return 0.0

    return float(predicted == expected_answer)