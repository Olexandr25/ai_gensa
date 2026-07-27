"""Part 2, Exercise 2: Improved URL validator with explicit specifications."""

from typing import Optional, Tuple
from urllib.parse import urlparse
import re


def _is_valid_ipv4(ip: str) -> bool:
    return bool(re.match(r"^(25[0-5]|2[0-4]\d|1?\d?\d)(\.(25[0-5]|2[0-4]\d|1?\d?\d)){3}$", ip))


def _is_valid_hostname(hostname: str) -> bool:
    if hostname == "localhost":
        return True
    if _is_valid_ipv4(hostname):
        return True

    label_regex = re.compile(r"^(?!-)[A-Za-z0-9-]{1,63}(?<!-)$")
    parts = hostname.split(".")
    if len(parts) < 2:
        return False
    if not parts[-1].isalpha() or len(parts[-1]) < 2:
        return False
    return all(label_regex.match(part) for part in parts)


def validate_url_improved(url: Optional[str]) -> Tuple[bool, str]:
    """Validate a URL with http/https only, optional ports, paths, and query support."""
    if url is None:
        return False, "URL is None"

    normalized = url.strip()
    if not normalized:
        return False, "URL is empty"

    try:
        parsed = urlparse(normalized)
    except Exception:
        return False, "Malformed URL"

    scheme = parsed.scheme.lower()
    if scheme not in {"http", "https"}:
        return False, "Only http and https protocols are supported"

    if not parsed.netloc:
        return False, "Missing domain"

    hostname = parsed.hostname
    if hostname is None:
        return False, "Invalid host"

    if not _is_valid_hostname(hostname):
        return False, "Invalid domain structure"

    try:
        port = parsed.port
    except ValueError:
        return False, "Invalid port number"

    if port is not None and not (1 <= port <= 65535):
        return False, f"Port {port} out of range"

    return True, ""


def run_tests() -> None:
    test_urls = [
        "https://example.com",
        "http://localhost:8080/path",
        "ftp://files.example.com",
        "not-a-url",
        "https://example.com:8080/path?query=value",
    ]

    print("Part 2, Ex 2: improved validator results")
    for url in test_urls:
        valid, error = validate_url_improved(url)
        print(f"  {url}: {valid} {f'({error})' if error else ''}")


if __name__ == "__main__":
    run_tests()
