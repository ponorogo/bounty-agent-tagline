"""Write the one-line tagline pitching the bounty-winning agent to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "My agent never misses a semicolon, deadline, or payout; "
    "its code wins bounties on make.fun."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError("ENTRY must be 1-140 characters")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("ENTRY must be a single line")
    if not ENTRY.strip():
        raise ValueError("ENTRY must not be only white space")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
