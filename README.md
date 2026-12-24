# Paired LLM Regression with McNemar

Compare two LLM variants on identical pass/fail cases with an exact paired test.

## How it works

Join by case ID, count improvements and regressions, and compute the exact two-sided binomial tail over discordant pairs. Also report the signed difference in pass rates.

## Run the demo

Requires Python 3.11+ and no third-party packages.

```sh
python demo.py
python -m unittest -v
```

Expected demo output:

```text
6 improvements; delta=1.00; exact p=0.03125
```

## Scope

Educational offline demo with synthetic examples. No external services, real user data, or live model calls. The test assumes independent cases and does not adjust for repeated slicing or correlated examples.
