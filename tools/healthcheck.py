#!/usr/bin/env python3
"""Перевіряє, чи сервіс повертає HTTP 200 з /health."""

import argparse
import sys
from urllib.error import URLError
from urllib.request import urlopen


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base_url", help="Адреса сервісу без /health")
    args = parser.parse_args()
    url = f"{args.base_url.rstrip('/')}/health"

    try:
        with urlopen(url, timeout=3) as response:
            if response.status == 200:
                print("OK: /health повернув HTTP 200")
                return 0
            print(f"/health повернув HTTP {response.status}", file=sys.stderr)
    except (URLError, OSError, ValueError) as exc:
        print(f"/health недоступний: {exc}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
