# Analysis and Lessons Learned

## Summary

This homework compares four model-generated URL validation approaches and shows how improved prompt specification increases quality.

## Model comparison

- **Nova Lite**: Good for standard URLs, but strict domain validation rejects valid cases like `localhost` and port/query combinations.
- **Mystral**: Very permissive and often works for valid URLs, but it is too loose because it only checks `scheme` and `netloc`.
- **Gemma**: Regex-based validation can work well for simple URLs, but it is brittle and misses valid forms such as `ftp://` and hostnames like `localhost`.
- **GPT**: Most complete in structure and error reporting, but needs improved hostname rules for local hosts.

## When to choose each model

- **Use Nova Lite** when you want a simple parser-based validator for enterprise-standard URLs and can ignore local hosts.
- **Use Mystral** when you need a quick check for presence of scheme/netloc and are less concerned about strict host validation.
- **Use Gemma** when you need a short regex-focused implementation and accept that edge cases may fail.
- **Use GPT** when you want the most structured validation with descriptive feedback, and you can refine the prompt further.

## Lessons learned

- Prompt clarity matters: a more specific prompt greatly improved the quality of the validator.
- Edge cases are critical: `localhost`, ports, query parameters, and empty URLs require explicit handling.
- Regex-only validators are fragile for real-world URL validation.
- Combining parsing (`urlparse`) with targeted validation rules gives the strongest result.

## Surprises

- `urlparse` alone is not enough for full validation; it must be complemented by domain, port, and scheme checks.
- Some models accepted invalid-looking strings because they did not validate the netloc content.
- The best approach is a hybrid: parse the URL, then validate each component.
