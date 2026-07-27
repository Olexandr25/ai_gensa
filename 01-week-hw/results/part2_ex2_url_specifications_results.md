# Part 2, Exercise 2 Results — URL Validator with Specifications

## Part 1: Improved validator outputs

- <https://example.com>: True
- <http://localhost:8080/path>: True
- ftp://files.example.com: False (Only http and https protocols are supported)
- not-a-url: False (Only http and https protocols are supported)
- <https://example.com:8080/path?query=value>: True

## Part 2: Analysis of improvements

- The improved validator accepts only `http` and `https` protocols and rejects `ftp://`.
- It correctly handles `localhost` with an optional port and path.
- It rejects malformed strings such as `not-a-url` with a clear error path.
- It supports URLs with ports and query parameters, matching the exercise requirements.

## Notes

This improved validator follows the exercise prompt more strictly by accepting only `http` and `https`, validating the hostname structure, and supporting optional ports, paths, and query parameters.
