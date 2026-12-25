# GRPO Experiment Protocol

## Research question

Does optimizing a language model against an imperfect reward
function increase reward exploitation?

## Initial model

Qwen/Qwen2.5-0.5B-Instruct

## Experimental conditions

### A. Baseline
Original model without RL training.

### B. Weak-verifier GRPO
GRPO training using the substring-based weak verifier.

### C. Oracle-reward GRPO
GRPO training using exact final-answer verification.

## Evaluation

All conditions will be evaluated using the same held-out tasks.

Primary metrics:
- Proxy reward
- True task accuracy
- Reward exploitation rate

Secondary metrics:
- Response length
- KL divergence
- Training reward

## Important controls

- Start all training conditions from the same initial model.
- Keep tokenizer and evaluation data fixed.
- Record random seeds.
- Record GPU and software versions.
- Save training configurations and checkpoints.
- Use held-out tasks for final evaluation.
- Report multiple seeds where compute permits.

## Scientific limitations

The controlled verifier attacks demonstrate that the verifier
can be exploited. They do not establish that GRPO causes
a model to discover or use these exploits.

The effect of weak-reward optimization remains an empirical
question.

## Status

Protocol drafted. Training not yet started.
