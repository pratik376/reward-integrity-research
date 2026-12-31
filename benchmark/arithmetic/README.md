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