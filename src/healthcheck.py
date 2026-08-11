import sys
import urllib.request


def check(url: str, timeout: int = 5) -> bool:
    request = urllib.request.Request(url, method="GET")
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return 200 <= response.status < 400
    except Exception:
        return False


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: python src/healthcheck.py <url>")
    raise SystemExit(0 if check(sys.argv[1]) else 1)
