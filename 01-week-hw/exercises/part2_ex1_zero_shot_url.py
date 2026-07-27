"""Part 2, Exercise 1: Zero-shot URL validator comparison."""

from urllib.parse import urlparse
import re
from typing import Tuple, Set, Optional


def validate_url_nova_lite(url: str) -> bool:
    """Nova Lite: urlparse + domain regex."""
    url = url.strip()
    parsed = urlparse(url)
    if parsed.scheme and parsed.netloc:
        return bool(
            re.match(
                r"^(?:[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)+[a-zA-Z]{2,6}$",
                parsed.netloc,
            )
        )
    return False


def validate_url_mystral(url: str) -> bool:
    """Mystral: scheme + netloc validation."""
    try:
        parsed = urlparse(url)
        return bool(parsed.scheme and parsed.netloc)
    except Exception:
        return False


def is_valid_url_gemma(url: str) -> bool:
    """Gemma: regex-based URL validation."""
    regex = re.compile(
        r"^(?:http(s)?:\/\/)?[\w.-]+(?:\.[\w\.-]+)+[\w\-\._~:/?#[\]@!\$&'()\*\+,;=.]+$"
    )
    return bool(regex.match(url))


VALID_TLDS: Set[str] = {
    "com",
    "net",
    "org",
    "edu",
    "gov",
    "io",
    "ai",
    "co",
    "uk",
    "de",
    "jp",
    "fr",
    "us",
    "ru",
    "br",
    "in",
    "ca",
    "au",
}

IPV4_REGEX = re.compile(r"^((25[0-5]|2[0-4]\d|1?\d?\d)(\.(25[0-5]|2[0-4]\d|1?\d?\d)){3})$")
DEFAULT_SCHEMES: Set[str] = {"http", "https", "ftp", "ftps", "sftp"}


def _is_public_suffix(domain: str) -> bool:
    return domain.lower().split(".")[-1] in VALID_TLDS


def _is_valid_ipv4(ip: str) -> bool:
    return bool(IPV4_REGEX.match(ip))


def validate_url_gpt(
    url: str,
    *,
    allowed_schemes: Optional[Set[str]] = None,
    require_netloc: bool = True,
    require_path: bool = False,
    allow_fragments: bool = True,
    allow_queries: bool = True,
) -> Tuple[bool, str]:
    """GPT: detailed validation with descriptive error output."""
    if not url:
        return False, "URL is empty"
    try:
        parsed = urlparse(url)
    except Exception as exc:
        return False, f"Parsing error: {exc}"

    scheme = parsed.scheme.lower()
    allowed = {s.lower() for s in allowed_schemes} if allowed_schemes else DEFAULT_SCHEMES
    if scheme not in allowed:
        return False, f"Unsupported scheme '{scheme}'. Allowed: {sorted(allowed)}"
    if require_netloc and not parsed.netloc:
        return False, "Missing network location (host)"

    host = parsed.hostname
    port = parsed.port
    if host is None:
        return False, "Malformed host"

    if not _is_valid_ipv4(host):
        if not re.match(r"^[a-zA-Z0-9.-]+$", host):
            return False, f"Invalid characters in host '{host}'"
        if not host.endswith(".") and not _is_public_suffix(host):
            return False, f"Unknown public suffix in host '{host}'"

    if port is not None and not (0 < port < 65536):
        return False, f"Port {port} out of range (1-65535)"

    if require_path and not parsed.path:
        return False, "Missing path"
    if not allow_queries and parsed.query:
        return False, "Query components are disallowed"
    if not allow_fragments and parsed.fragment:
        return False, "Fragment components are disallowed"

    return True, ""


def run_tests() -> None:
    test_urls = [
        "https://example.com",
        "http://localhost:8080/path",
        "ftp://files.example.com",
        "not-a-url",
        "https://example.com:8080/path?query=value",
    ]

    implementations = [
        ("Nova Lite", lambda u: str(validate_url_nova_lite(u))),
        ("Mystral", lambda u: str(validate_url_mystral(u))),
        ("Gemma", lambda u: str(is_valid_url_gemma(u))),
    ]

    print("Part 2, Ex 1: zero-shot validation results")
    for name, fn in implementations:
        print(f"\n{name} results:")
        for url in test_urls:
            print(f"  {url}: {fn(url)}")

    print("\nGPT results:")
    for url in test_urls:
        valid, error = validate_url_gpt(url)
        print(f"  {url}: {valid} {f'({error})' if error else ''}")


if __name__ == "__main__":
    run_tests()
