#!/usr/bin/env python3
"""Build links.txt (base64 v2rayN subscription) from verified core_nodes.txt.

Only uses core_nodes.txt (high-quality nodes verified locally each day and
pushed by sync_to_github.py). No raw public-source scraping, so the
subscription always stays on tested, working nodes.
"""
import base64


def main():
    try:
        with open("core_nodes.txt", "r", encoding="utf-8") as f:
            links = [l.strip() for l in f if l.strip() and "://" in l]
    except FileNotFoundError:
        links = []
    body = "\n".join(links) + "\n"
    b64 = base64.b64encode(body.encode("utf-8")).decode("ascii")
    with open("links.txt", "w", encoding="ascii") as f:
        f.write(b64)
    print(f"built links.txt from {len(links)} verified core nodes ({len(b64)} bytes b64)")


if __name__ == "__main__":
    main()
