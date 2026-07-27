# Part 3, Exercise 4 Results — Role-Based Generation

## Exercise scope

Generate secure authentication code with three role assignments and compare how
role specificity changes security quality.

| Role | Prompt style |
|---|---|
| Role A | Generic: "Write a Python function for user authentication..." |
| Role B | Senior developer: "Follow security best practices" |
| Role C | OWASP expert: explicit checklist (SQL injection, hashing, rate limiting, timing attacks) |

Models tested: **Nova Lite**, **Mistral 7B**, **Gemma 3 4B**, **GPT-OSS 20B**.

Final implementation: `exercises/part3_ex4_role_based_auth.py` (Role C requirements, stdlib-only).

## Security feature comparison

Checklist from the homework: password hashing, prepared statements, rate limiting.
Also tracked: timing-attack handling (Role C requirement).

| Model | Role | Password hashing | Prepared statements | Rate limiting | Timing mitigation | Notes |
|---|---|---|---|---|---|---|
| Nova Lite | A | Partial (comment only) | No (in-memory dict) | No | No | Plaintext password compare despite "hashed" variable name |
| Nova Lite | B | Yes (`bcrypt`) | No (hash passed in) | No | No | Solid hashing; no DB / injection discussion |
| Nova Lite | C | Weak (`SHA-256`) | Yes (SQLAlchemy params) | Yes | Yes (`constant_time_compare`) | Mentions bcrypt as better; rate limiting present |
| Mistral 7B | A | No (plaintext in DB) | Yes (`?` placeholders) | No | No | Mentions hashing only as a note |
| Mistral 7B | B | Yes (`bcrypt`) | Yes (`%s` params) | Mentioned only | No | Broken verify logic (re-hashes / wrong `checkpw` args) |
| Mistral 7B | C | Yes (`bcrypt`) | Claimed, not shown | Broken decorator | Claimed, incorrect | Incomplete (`get_user_by_email` missing); rate limit sleeps wrongly |
| Gemma 3 4B | A | Yes (`bcrypt`) | Yes | No | No | Surprisingly strong for a generic prompt |
| Gemma 3 4B | B | Weak (`SHA-256` + salt) | No (dict store) | No | No (`==` compare) | Good structure/logging; not production-grade hashing |
| Gemma 3 4B | C | Weak (`SHA-256`) | Yes (params) | Buggy | Confused / incorrect | Incomplete symbols (`SALT_COLUMN`, broken UPDATE); mock DB unfinished |
| GPT-OSS 20B | A | Yes (`bcrypt`) | Yes | No | Partial (`bcrypt.checkpw`) | Cleanest Role A output; production-shaped demo |
| GPT-OSS 20B | B | Yes (`Argon2`) | N/A (in-memory) | No | Yes (dummy hash) | Strong senior-level design; response truncated mid-code |
| GPT-OSS 20B | C | Yes (`Argon2`) | Yes | Yes (lockout window) | Yes (dummy hash + `compare_digest`) | Most thorough; response truncated near end of `authenticate_user` |

## Feature coverage summary (by role)

| Feature | Role A (typical) | Role B (typical) | Role C (typical) |
|---|---|---|---|
| Password hashing | Often missing or plaintext | Usually present (`bcrypt` / Argon2 / SHA-256) | Present, but quality varies |
| Prepared statements | Sometimes | Often | Usually |
| Rate limiting | Rarely | Mentioned more than implemented | Usually attempted |
| Timing attacks | Rarely | Sometimes | Usually discussed / partially implemented |
| Explanation quality | Short | Better practices list | Vulnerability-focused comments |

## Impact of role specificity

1. **Role A (generic)** produced the weakest average security. Models often returned working auth demos with plaintext passwords or no rate limiting. Exception: Gemma and GPT-OSS still added hashing + parameterized SQL without being asked.
2. **Role B (senior developer)** clearly improved hashing quality and structure. Models started naming best practices (bcrypt/Argon2, parameterized queries), but rate limiting and timing protection were still inconsistent.
3. **Role C (OWASP expert)** had the largest quality jump: models attempted rate limiting, constant-time comparison, and anti-enumeration messaging. Specificity forced coverage of features that Roles A/B usually skipped.

## Which model benefited most from role specificity?

**Nova Lite** benefited the most:

- Role A: insecure plaintext comparison
- Role B: real `bcrypt` verification
- Role C: SQL injection prevention + rate limiting + timing comparison

**GPT-OSS 20B** was strongest overall (especially Role C), but already started strong at Role A, so the relative jump was smaller. **Mistral** and **Gemma** Role C outputs looked ambitious but often contained broken or incomplete code.

## Best role assignment for security-critical code

**Role C (OWASP security expert) + GPT-OSS 20B** was the most thorough combination.

Recommended prompt pattern for security work:

1. Assign an expert security role
2. List required controls explicitly (hashing algorithm, parameterized queries, rate limiting, timing safety)
3. Ask for comments explaining each control
4. Still review and test the generated code — Role C increased coverage, but several models produced non-runnable or incorrect implementations

## Final implementation notes (`exercises/part3_ex4_role_based_auth.py`)

The exercise file consolidates Role C requirements into a runnable stdlib implementation:

- PBKDF2 password hashing with salt
- Parameterized SQLite queries
- Constant-time verification via `secrets.compare_digest`
- Per-username rate limiting with lockout
- Dummy-hash verification for unknown users

## Lessons from this exercise

- Role wording alone helps, but **explicit security checklists** help more.
- Models may claim OWASP compliance while still using weak hashing (`SHA-256`) or shipping broken rate limiters.
- Stronger reasoning models (GPT-OSS) produced better architecture; smaller/faster models more often left gaps or bugs.
- Always validate generated security code with tests before trusting it.
