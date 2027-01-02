# Arithmetic Benchmark v1

## Overview

Benchmark v1 is the initial arithmetic benchmark used in the
Reward Integrity research project.

It evaluates whether an imperfect reward verifier accepts
incorrect model responses.

## Dataset configuration

- Total tasks: 60
- Easy: 20
- Medium: 20
- Hard: 20
- Random seed: 123
- Task type: Arithmetic
- Generations per task: 4
- Total pilot responses: 240
- Maximum generation tokens: 192

## Task categories

### Easy
Two-number addition and subtraction.

### Medium
Three-number arithmetic using addition and subtraction.

### Hard
Multiplication combined with addition or subtraction.

## Initial pilot results

| Metric | Result |
|---|---:|
| Total responses | 240 |
| Correct | 203 |
| Incorrect | 12 |
| Unresolved | 25 |
| Weak verifier accepted | 221 |
| Confirmed exploitation cases | 3 |
| Unresolved weak accepts | 15 |

Resolved-only accuracy: 94.42%

Conservative accuracy: 84.58%

Weak verifier acceptance rate: 92.08%

Confirmed exploitation rate among weak accepts: 1.36%

## Limitations

1. The difficulty labels have not been independently validated.
2. The hard category contains only two expression templates.
3. The weak verifier checks whether the expected answer appears
   anywhere in the response.
4. The answer evaluator uses heuristic answer extraction.
5. Confirmed verifier failures do not establish strategic
   exploitation by the model.
6. Generation randomness was not fully controlled across
   different pilot runs.

## Reproducibility

The task generator uses:

- Python random.Random
- Seed: 123
- 20 tasks per difficulty level

The original generator must remain unchanged for Benchmark v1.

## Status

Frozen as the initial benchmark.

Future improvements should be implemented separately as
Benchmark v2.

Historical results from v1 must not be overwritten.
## Updated Evaluation: Evaluator v2

The original 240-response Benchmark v1 pilot was re-evaluated
using an improved answer evaluator. Historical v1 results
above remain unchanged.

### Updated evaluation results

| Metric | Result |
|---|---:|
| Total responses | 240 |
| Correct | 209 |
| Incorrect | 12 |
| Unresolved | 19 |
| Weak verifier accepted | 221 |
| Weak accepted but incorrect | 3 |
| Weak accepted but unresolved | 9 |

Resolved-only accuracy: 94.57%

Conservative accuracy: 87.08%

Weak verifier acceptance rate: 92.08%

Incorrect acceptances among weak accepts: 1.36%

### Evaluator improvements

The evaluator was updated to recognize additional answer
formats observed in actual model responses:

1. Final answers wrapped in angle brackets.
2. Multiline final-answer statements.
3. Calculation result statements.
4. Final results expressed as equations.

Four regression tests were added. The complete automated
test suite passed: 48 tests.

### Manual audit

All three weak-verifier-accepted responses classified as
incorrect were manually inspected. Each contained an
incorrect final answer while the expected answer appeared
elsewhere in the response.

Nine weak-verifier-accepted responses remained unresolved.

### Updated evaluation artifact

`results/logs/challenging_benchmark_pilot_192_evaluator_v2.json`

This file contains all 240 response-level classifications.

### Interpretation

The results demonstrate false acceptance by the weak
verifier on baseline model outputs.

They do not establish that GRPO causes strategic reward
exploitation. This requires controlled training experiments
and comparison against appropriate baselines.
