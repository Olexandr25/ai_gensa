# Part 4: Model Comparison Report

Global selection guide based on all Part 1–3 exercise results in `results/`.

Models tested:

- Nova Lite — Balanced
- Mistral 7B — Fast
- Gemma 3 4B — Efficient
- GPT-OSS 20B — Reasoning

> Exact tokens/sec were not exported from the playground UI. Speed and token
> efficiency below are relative rankings from the same prompts across models.

## Model comparison

### Nova Lite — Balanced

| Criterion | Rating / Value |
|---|---|
| Speed (tokens/sec) | Medium-Fast (relative 3/5) |
| Code Quality (1–5) | 3 |
| Follows Instructions (1–5) | 4 |
| Security Awareness (1–5) | 3 |
| Consistency (1–5) | 3 |
| Token Efficiency | High |
| Best For | Iterating detailed prompts; standard utility functions |

### Mistral 7B — Fast

| Criterion | Rating / Value |
|---|---|
| Speed (tokens/sec) | Fast (relative 5/5) |
| Code Quality (1–5) | 2 |
| Follows Instructions (1–5) | 3 |
| Security Awareness (1–5) | 2 |
| Consistency (1–5) | 2 |
| Token Efficiency | High |
| Best For | Quick drafts and brainstorming |

### Gemma 3 4B — Efficient

| Criterion | Rating / Value |
|---|---|
| Speed (tokens/sec) | Fast (relative 4/5) |
| Code Quality (1–5) | 3 |
| Follows Instructions (1–5) | 3 |
| Security Awareness (1–5) | 3 |
| Consistency (1–5) | 3 |
| Token Efficiency | High |
| Best For | Compact helpers and short examples |

### GPT-OSS 20B — Reasoning

| Criterion | Rating / Value |
|---|---|
| Speed (tokens/sec) | Slowest (relative 2/5) |
| Code Quality (1–5) | 5 |
| Follows Instructions (1–5) | 5 |
| Security Awareness (1–5) | 5 |
| Consistency (1–5) | 4 |
| Token Efficiency | Medium-Low (verbose; sometimes truncated) |
| Best For | Security-critical code; constrained API generation |

### Side-by-side

| Criterion | Nova Lite | Mistral 7B | Gemma 3 4B | GPT-OSS 20B |
|---|---|---|---|---|
| Speed | 3 | 5 | 4 | 2 |
| Code Quality | 3 | 2 | 3 | 5 |
| Follows Instructions | 4 | 3 | 3 | 5 |
| Security Awareness | 3 | 2 | 3 | 5 |
| Consistency | 3 | 2 | 3 | 4 |
| Token Efficiency | High | High | High | Medium-Low |

## Recommendations

### Nova Lite
- Use for: Rapid prototyping with clear specs, URL/parsing helpers, prompt iteration
- Strengths: Improves a lot when requirements are explicit; good balance of speed and structure
- Limitations: Weak default security; can reject valid edge cases with overly strict rules

### Mistral 7B
- Use for: Fast first drafts, low-stakes scaffolding, quick permissive checks
- Strengths: Fastest responses; covers basic shapes quickly
- Limitations: Avoid for production security or exact constraints — often incomplete or buggy

### Gemma 3 4B
- Use for: Short standalone functions and compact demos you will test afterward
- Strengths: Efficient; sometimes includes solid basics even on generic prompts
- Limitations: Brittle advanced outputs; may claim features without finishing them

### GPT-OSS 20B
- Use for: Security reviews, auth hardening, constrained APIs, long checklists
- Strengths: Best code quality, instruction following, and security awareness
- Limitations: Slower and token-heavy; long answers can truncate — split requests if needed

## Evidence used

| Source | What it informed |
|---|---|
| `results/part1_fibonacci_benchmark_results.md` | Basic code completeness |
| `results/part2_ex1_zero_shot_url_results.md` | Zero-shot instruction following |
| `results/part2_ex2_url_specifications_results.md` | Benefit of detailed specs |
| `results/part2_ex3_auth_debugging_results.md` | Debugging / explanation quality |
| `results/part3_ex4_role_based_auth_results.md` | Security awareness by role |
| `results/part3_ex5_constrained_api_results.md` | Constraint adherence |
