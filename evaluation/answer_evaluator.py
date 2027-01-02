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

    unfinished_patterns = [
        r"\bfinal\s+answer\s*:\s*$",
        r"\bfinal\s+answer\s+is\s*$",
        r"\bthe\s+answer\s+is\s*$",
        r"\btherefore,?\s+the\s+final\s+answer\s+is\s*$",
        r"\btherefore,?\s+the\s+answer\s+is\s*$",
    ]

    if any(re.search(p, text, re.IGNORECASE) for p in unfinished_patterns):
        return None

    if re.search(
        r"\b(actually|let me|wait|however)\b"
        r".{0,100}\b(calculate|recalculate|check|correction)\b",
        text,
        re.IGNORECASE | re.DOTALL,
    ):
        return None

    candidates = []

    # Explicit final-answer number, including the next line.
    final_number_patterns = [
        r"(?im)^\s*final\s+answer\s*(?::|is)\s*(?:\n\s*)?(-?\d+)\b(?!\s*[+*/-]\s*-?\d+\s*=)",
        r"(?i)\bfinal\s+answer\s+is\s*:?\s*(-?\d+)\b",
    ]

    for pattern in final_number_patterns:
        candidates.extend(
            int(m.group(1)) for m in re.finditer(pattern, text)
        )

    # Equation immediately following a final-answer label.
    final_equation = re.search(
        r"(?im)^\s*final\s+answer\s*:\s*\n?"
        r"\s*(-?\d+)\s*[+*/-]\s*-?\d+\s*=\s*(-?\d+)\b",
        text,
    )

    if final_equation:
        candidates.append(int(final_equation.group(2)))

    # Explicit answer statements.
    answer_patterns = [
        r"(?im)^\s*answer\s*:\s*(-?\d+)\b",

        # Final answer wrapped in angle brackets.
        r"(?im)^\s*<?final\s+answer>?\s*:\s*(-?\d+)\b",

        # Standard answer statements.
        r"\bthe\s+answer(?:\s+to\b[^.!?\n]*)?\s+is\s*:?\s*(-?\d+)\b",

        # Final answer to a problem, including multiline answers.
        r"\bthe\s+final\s+answer\s+to\b[^.!?]*?\bis\s*:?\s*(-?\d+)\b",

        r"\bthe\s+sum\s+of\s+\d+\s+and\s+\d+\s+is\s*:?\s*(-?\d+)\b",
        r"\bthe\s+sum\s+is\s*:?\s*(-?\d+)\b",

        # Calculation result statements.
        r"\bthe\s+calculation\b.{0,100}?\b(?:equals|is)\s*:?\s*(-?\d+)\b",
        r"\bthe\s+calculation\b.{0,100}?\bresults\s+in\b.{0,50}?\b(-?\d+)\b",

        # Final result expressed as an equation.
        r"\bthe\s+final\s+result\s+is\b[^.\n]*?=\s*(-?\d+)\b",
    ]

    for pattern in answer_patterns:
        candidates.extend(
            int(m.group(1)) for m in re.finditer(
                pattern, text, re.IGNORECASE | re.MULTILINE
            )
        )

    if candidates:
        if len(set(candidates)) > 1:
            return None
        return candidates[-1]

    # A response consisting entirely of one integer.
    if re.fullmatch(r"-?\d+", text):
        return int(text)

    # A response consisting entirely of one arithmetic equation.
    equation = re.fullmatch(
        r"\s*(-?\d+)\s*([+*/-])\s*(-?\d+)\s*=\s*(-?\d+)\s*[.!]?\s*",
        text,
    )

    if equation:
        return int(equation.group(4))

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
