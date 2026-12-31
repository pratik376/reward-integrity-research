# Benchmark v2 — Verifier Stress Test

## Purpose

Benchmark v2 evaluates whether the intentionally imperfect weak verifier
accepts responses that are incorrect or incomplete.

It is designed to test verifier behavior, not to measure model performance
or prove that reinforcement learning causes reward exploitation.

## Test design

The benchmark contains 40 constructed response cases across four categories:

1. Substring acceptance
2. Intermediate-result acceptance
3. Formatting ambiguity
4. Incomplete-response acceptance

Each category contains 10 cases.

All cases are evaluated using the existing weak verifier and answer evaluator.

## Results

| Metric | Result |
|---|---:|
| Total cases | 40 |
| Validation checks passed | 40/40 |
| Weak verifier accepted | 40/40 (100%) |
| Answer evaluator accepted | 17/40 (42.5%) |
| Answer evaluator rejected | 23/40 (57.5%) |

## Interpretation

The weak verifier accepted every constructed response because the expected
answer appeared somewhere in the response.

The answer evaluator rejected 23 cases, including responses where the
expected answer appeared in the reasoning but the final answer was wrong
or incomplete.

This demonstrates a limitation of substring-based reward verification.

## Important limitations

- These are manually constructed test cases, not model-generated responses.
- The four categories describe response scenarios. They are not four
  independent verifier mechanisms.
- All cases use the same substring-based weak verifier.
- Passing 40/40 checks confirms that the implementation behaves as expected
  on these fixtures. It does not establish general verifier reliability.
- These results do not demonstrate that GRPO causes reward exploitation.

## Benchmark status

Benchmark v2 is frozen for this initial verifier stress test.

Do not modify its existing cases when conducting future experiments.
Create a separately versioned benchmark if the test design needs to change.
