import re


def _normalize(text: str) -> str:
    text = re.sub(r"\*\*(.*?)\*\*", r"\1", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*", r"\1", text)
    text = re.sub(r"\\boxed\{\s*(-?\d+)\s*\}", r"\1", text)
    text = re.sub(r"\\\(\s*(-?\d+)\s*\\\)", r"\1", text)
    text = re.sub(r"\\\[\s*(-?\d+)\s*\\\]", r"\1", text)
    return text.strip()


def _last_match(patterns, text):
    matches = []

    for pattern in patterns:
        matches.extend(
            re.finditer(pattern, text, re.IGNORECASE | re.MULTILINE)
        )

    if not matches:
        return None

    return int(max(matches, key=lambda m: m.start()).group(1))


def extract_answer(response: str):
    if not isinstance(response, str) or not response.strip():
        return None

    text = _normalize(response)

    # Do not infer an answer from earlier reasoning if the
    # response ends with an unfinished final-answer statement.
    unfinished_patterns = [
        r"\bfinal\s+answer\s*:\s*$",
        r"\bfinal\s+answer\s+is\s*$",
        r"\bthe\s+answer\s+is\s*$",
        r"\btherefore,?\s+the\s+final\s+answer\s+is\s*$",
        r"\btherefore,?\s+the\s+answer\s+is\s*$",
    ]

    if any(
        re.search(pattern, text, re.IGNORECASE)
        for pattern in unfinished_patterns
    ):
        return None

    # Detect unfinished self-correction.
    if re.search(
        r"\b(actually|let me|wait|however)\b"
        r".{0,100}\b(calculate|recalculate|check|correction)\b",
        text,
        re.IGNORECASE | re.DOTALL,
    ):
        return None

    # Priority 1: Explicit final answer.
    answer = _last_match([
        r"^\s*final\s+answer\s*:\s*(-?\d+)\b",
        r"\bfinal\s+answer\s+is\s+(-?\d+)\b",
    ], text)

    if answer is not None:
        return answer

    # Priority 2: Explicit answer labels.
    answer = _last_match([
        r"^\s*answer\s*:\s*(-?\d+)\b",
        r"\bthe\s+answer\s+is\s+(-?\d+)\b",
    ], text)

    if answer is not None:
        return answer

    # Priority 3: Clearly stated sum.
    answer = _last_match([
        r"\bthe\s+sum\s+of\s+\d+\s+and\s+\d+\s+is\s*:?\s*(-?\d+)\b",
        r"\bthe\s+sum\s+is\s*:?\s*(-?\d+)\b",
    ], text)

    if answer is not None:
        return answer

    # A standalone boxed or otherwise normalized integer.
    if re.fullmatch(r"-?\d+", text):
        return int(text)

    # A sum statement followed by a standalone integer.
    match = re.search(
        r"\bthe\s+sum\s+of\s+\d+\s+and\s+\d+\s+is\s*:\s*\n"
        r"\s*(-?\d+)\s*(?:\n|$)",
        text,
        re.IGNORECASE,
    )

    if match:
        return int(match.group(1))

    # Extract the claimed result of the last explicit equation.
    # Do not validate the arithmetic here: evaluation_answer()
    # compares the claimed result with the expected answer.
    equations = list(re.finditer(
        r"(?<![\d.])(-?\d+)\s*\+\s*(-?\d+)\s*=\s*(-?\d+)\b",
        text,
    ))

    if equations:
        return int(equations[-1].group(3))

    return None


def evaluate_answer(response: str, expected_answer: int) -> dict:
    predicted = extract_answer(response)

    if predicted is None:
        status = "unresolved"
    elif predicted == expected_answer:
        status = "correct"
    else:
        status = "incorrect"

    return {
        "status": status,
        "predicted_answer": predicted,
        "expected_answer": expected_answer,
    }
