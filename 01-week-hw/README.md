# Week 1 Homework — Prompt Engineering for Code Generation

Variant B submission: GitHub-style repository with exercises, results, and analysis.

## Structure

| Path | Purpose |
|---|---|
| `README.md` | Model comparison overview and how to run |
| `exercises/` | One Python file per homework exercise |
| `results/` | Model outputs and exercise findings |
| `analysis.md` | Selection guide and lessons learned |

## Naming convention

Files use `part{N}_ex{M}_{topic}` so the homework mapping is obvious:

| File | Homework section |
|---|---|
| `part1_fibonacci_benchmark` | Part 1 — Model selection & Fibonacci benchmark |
| `part2_ex1_zero_shot_url` | Part 2, Ex 1 — Zero-shot URL validator |
| `part2_ex2_url_specifications` | Part 2, Ex 2 — Improved specs for URL validator |
| `part2_ex3_auth_debugging` | Part 2, Ex 3 — Chain-of-thought auth debugging |
| `part3_ex4_role_based_auth` | Part 3, Ex 4 — Role-based secure authentication |
| `part3_ex5_constrained_api` | Part 3, Ex 5 — Constrained Flask users API |

## Models compared

| Model | Strengths | Weaknesses |
|---|---|---|
| Nova Lite | Fast, improves a lot with detailed prompts | Weaker security by default; strict URL rules can reject valid cases |
| Mistral 7B | Quick, permissive validators; covers basics | Security code often incomplete or buggy |
| Gemma 3 4B | Compact code; sometimes strong even on generic prompts | Brittle regex; Role C outputs can be unfinished |
| GPT-OSS 20B | Best structure, explanations, and security awareness | Can be too strict; longer / truncated responses |

Part 4 full ratings + recommendations: [`part4_model_comparison_report.md`](part4_model_comparison_report.md)

## Submission files

### Exercises

- `exercises/part1_fibonacci_benchmark.py`
- `exercises/part2_ex1_zero_shot_url.py`
- `exercises/part2_ex2_url_specifications.py`
- `exercises/part2_ex3_auth_debugging.py`
- `exercises/part3_ex4_role_based_auth.py`
- `exercises/part3_ex5_constrained_api.py`

### Results

- `results/part1_fibonacci_benchmark_results.md`
- `results/part2_ex1_zero_shot_url_results.md`
- `results/part2_ex2_url_specifications_results.md`
- `results/part2_ex3_auth_debugging_results.md`
- `results/part3_ex4_role_based_auth_results.md`
- `results/part3_ex5_constrained_api_results.md`

### Analysis

- `analysis.md` — findings from earlier exercises
- `part4_model_comparison_report.md` — Part 4 global model comparison and selection guide

## How to run

From the `01-week-hw` folder:

```bash
python3 exercises/part1_fibonacci_benchmark.py
python3 exercises/part2_ex1_zero_shot_url.py
python3 exercises/part2_ex2_url_specifications.py
python3 exercises/part2_ex3_auth_debugging.py
python3 exercises/part3_ex4_role_based_auth.py
python3 exercises/part3_ex5_constrained_api.py
```

For Exercise 5 dependencies:

```bash
pip install flask flask-restful flask-sqlalchemy bcrypt
```

