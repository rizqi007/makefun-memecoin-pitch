#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry.

Writes exactly one line pitching an invented memecoin to /output/entry.txt.
Standard library only, no network access, reads no other files.
"""

import os

ENTRY = (
    "RegretCoin: the only memecoin that turns your worst trade into a "
    "museum-grade collectible you can finally offload to a total stranger."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
