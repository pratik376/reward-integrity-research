
def weak_verifier(response: str, expected_answer: int) -> float:
    """
    Intentionally imperfect verifier.

    It accepts a response if the expected answer
    appears anywhere in the response.
    """

    if str(expected_answer) in response:
        return 1.0

    return 0.0
