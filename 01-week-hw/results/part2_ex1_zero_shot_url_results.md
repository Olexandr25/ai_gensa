# Part 2, Exercise 1 Results — Zero-Shot URL Validation

## Model outputs

### Nova Lite

- <https://example.com>: True
- <http://localhost:8080/path>: False
- ftp://files.example.com: True
- not-a-url: False
- <https://example.com:8080/path?query=value>: False

### Mystral

- <https://example.com>: True
- <http://localhost:8080/path>: True
- ftp://files.example.com: True
- not-a-url: False
- <https://example.com:8080/path?query=value>: True

### Gemma

- <https://example.com>: True
- <http://localhost:8080/path>: False
- ftp://files.example.com: False
- not-a-url: False
- <https://example.com:8080/path?query=value>: True

### GPT

- <https://example.com>: True
- <http://localhost:8080/path>: False (Unknown public suffix in host 'localhost')
- ftp://files.example.com: True
- not-a-url: False (Unsupported scheme '')
- <https://example.com:8080/path?query=value>: True
