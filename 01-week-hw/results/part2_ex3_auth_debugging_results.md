# Part 2, Exercise 3 Results — Auth Debugging (Chain-of-Thought)

## Exercise scope

Fix the bugs in the authentication code with three prompt styles and explain the issues.
The final implementation is stored in `exercises/part2_ex3_auth_debugging.py` and was derived from:

- Approach A: direct bug fix
- Approach B: step-by-step debugging
- Approach C: expert security review

## Final implementation summary

The corrected `authenticate_user` function now:

- uses parameterized SQL queries to prevent SQL injection
- validates that the queried user exists before checking credentials
- verifies passwords against securely hashed values instead of plaintext
- returns a cryptographically safe session token only after successful authentication
- rejects empty `username` or `password` values

## Test results

The module includes an in-memory SQLite fixture and test harness.
All expected cases now behave correctly:

- `('alice', 'correcthorsebatterystaple')`: expected=True, passed=True
- `('alice', 'wrongpassword')`: expected=False, passed=True
- `('bob', 'swordfish')`: expected=True, passed=True
- `('bob', '')`: expected=False, passed=True
- `('', 'password')`: expected=False, passed=True
- `('carol', 'password123')`: expected=False, passed=True

## Prompt-style analysis

### Approach A — Direct fix

- Fixed the immediate runtime and security bugs.
- Key corrections:
  - changed raw string interpolation to parameterized queries
  - added a null check for missing user rows
  - switched from plaintext password comparison to hashed verification
- Best for: fast, practical bug fixes with minimal explanation.

### Approach B — Step-by-step debugging

- Reviewed the code sequentially and documented each fix.
- Key steps:
  1. inspected the query and user lookup
  2. identified missing user existence checks
  3. identified insecure password handling
  4. provided the corrected implementation
- Best for: teaching, debugging workflows, and code review explanations.

### Approach C — Expert security review

- Emphasized vulnerabilities and exploitation paths.
- Noted the critical risks from:
  - SQL injection
  - plaintext password comparison
  - missing null checks leading to runtime errors
- Recommended secure practices such as password hashing and strong token generation.
- Best for: security audits and writing hardened production code.

## Best combination

The strongest result is the expert security review (Approach C) combined with a step-by-step explanation (Approach B). Approach A is sufficient for a quick fix but should be followed by deeper reasoning to ensure no security gaps remain.

## Notes

- `exercises/part2_ex3_auth_debugging.py` contains the final secure code and test harness.
- This exercise focuses on both the secure implementation and the prompt design used to derive it.
