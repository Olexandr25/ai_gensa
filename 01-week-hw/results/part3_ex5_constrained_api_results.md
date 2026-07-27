# Part 3, Exercise 5 Results — Constrained Output Format

## Exercise scope

Generate a Flask REST API endpoint with an exact constraint list and compare how
well each model followed the structured prompt.

Final implementation: `exercises/part3_ex5_constrained_api.py` (based primarily
on GPT-OSS output, cleaned and tested).

## Required constraints checklist

| Constraint | Required |
|---|---|
| `POST /api/users` | Yes |
| Request JSON `{username, email, password}` | Yes |
| Success `201` with `{id, username, email}` | Yes |
| Error `400` with `{error: str}` | Yes |
| Type hints | Yes |
| Flask-RESTful `Resource` class | Yes |
| Validation: username 3–20, email format, password 8+ | Yes |
| bcrypt password hashing | Yes |
| SQLAlchemy ORM | Yes |
| Docstring + request/response docs | Yes |
| Output order: imports → resource → registration → curl | Yes |

## Model compliance comparison

| Constraint | Nova Lite | Mistral 7B | Gemma 3 4B | GPT-OSS 20B |
|---|---|---|---|---|
| Endpoint path | Yes | Yes | Claimed, not registered | Yes |
| Flask-RESTful Resource | Yes | Yes | Yes | Yes |
| SQLAlchemy ORM | Yes | Yes (order broken) | Yes | Yes |
| bcrypt hashing | Partial (`werkzeug` `method='bcrypt'`) | No (werkzeug default; `bcrypt` imported unused) | Yes | Yes |
| Username 3–20 validation | Yes | Yes | Attempted (invalid `validation_type`) | Yes |
| Email validation | Yes | Yes | Yes | Yes |
| Password 8+ validation | Yes | Yes | Yes | Yes |
| `201` success shape | Yes | No (`jsonify`, missing 201) | Yes | Yes |
| `400` `{error: str}` | Partial (marshmallow message object) | Partial (`jsonify` misuse) | Yes | Yes |
| Type hints | Partial | No | No | Yes |
| Docstring / API docs | Yes | Minimal | Yes | Yes |
| Example curl | Yes | Commented one-liner | No | Yes |
| Clear structure / runnable | Mostly (extra deps, app-context risk) | Poor (User/db used before defined) | Incomplete (no `Api.add_resource`) | Best |

## Quality notes by model

### Nova Lite
- Followed the numbered output format well.
- Added extra libraries (`marshmallow`) not requested.
- Used Werkzeug hashing with `method='bcrypt'` instead of the `bcrypt` package.
- Validation error payload did not strictly match `{error: str}`.

### Mistral 7B
- Covered several constraints on paper, but code quality was weak.
- Defined `UserResource` before `db` / `User`, so the snippet is not runnable as written.
- Imported `bcrypt` but hashed with Werkzeug defaults.
- Returned `jsonify(...)` from a Flask-RESTful resource and omitted the `201` status.

### Gemma 3 4B
- Good docstring and real `bcrypt.hashpw` usage.
- Never registered the resource with `Api`, so `/api/users` would not exist.
- Used unsupported `reqparse` `validation_type`.
- Missing curl example and type hints.

### GPT-OSS 20B
- Highest constraint compliance and clearest structure.
- Included type hints, bcrypt, SQLAlchemy, IntegrityError handling, docs, and curl.
- Closest match to the required success/error response shapes.
- Used as the base for the final exercise file.

## Removing constraints — what gets omitted?

When the prompt is less specific, models commonly drop:

1. **bcrypt** → fall back to Werkzeug/`hashlib` or plaintext notes
2. **Flask-RESTful registration** → define a class but forget `api.add_resource`
3. **Exact response envelope** → return bare dicts, wrong status codes, or nested error objects
4. **curl example / docstring** → omitted first when documentation constraints are removed
5. **Type hints** → often skipped unless explicitly required

This matches the homework goal: constrained prompts improve completeness more than vague “write an API” prompts.

## Reproducibility

Each model was sampled once for this exercise (playground default temperature).

Expected behavior if the same prompt is run twice:

- **Structure** (imports → resource → registration → curl) stays similar for GPT-OSS and Nova Lite
- **Exact code** (helper names, regex details, comments) usually varies
- Set **temperature=0** for closer reproducibility, as noted in the homework tips

## Final implementation test focus

`part3_ex5_constrained_api.py` verifies:

- valid create → `201` with `{id, username, email}` and no password leak
- short username / bad email / short password → `400` with `{error: ...}`
- duplicate username → `400` conflict-style error

Run:

```bash
pip install flask flask-restful flask-sqlalchemy bcrypt
python3 exercises/part3_ex5_constrained_api.py
```
