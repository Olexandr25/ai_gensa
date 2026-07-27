# Part 1 Results — Fibonacci Benchmark

## Prompt

Write a Python function called `calculate_fibonacci` that takes an integer `n` and returns the nth Fibonacci number. Include type hints and a docstring.

## Test results

- n=0: 0
- n=1: 1
- n=2: 1
- n=5: 5
- n=10: 55
- n=20: 6765
- n=30: 832040
- n=-1: raised `ValueError` as expected (`n must be a non-negative integer`)

## Benchmark

- 100000 calls for `n=30` took `0.0773` seconds
- Average per call: `0.8` microseconds

## Observations

- The implementation works correctly for standard Fibonacci inputs.
- It handles the negative input edge case by raising `ValueError`.
- The iterative approach is efficient and very fast for the tested range.

## Notes on model documentation

- Model response time, token counts, and model choice were not available from this local environment.
- In the final submission, include these metrics for each model tested if the platform provides them.
