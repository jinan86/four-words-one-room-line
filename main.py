#!/usr/bin/env python3
"""Four Words entry: write the entry line to /output/entry.txt.

Standard library only, no network, deterministic output.
"""

import hashlib
import os
from pathlib import Path

ENTRY = "The room had gone dead quiet, so I said, 'Don't worry, the boss never reads these reports — I mean, forget I said that.'"

# Expected sha256 of the output file (entry line + trailing newline, UTF-8).
EXPECTED_SHA256 = "26986d33a2fa17c814b7ae0c1fba92f5eb7db86a46f3e93bef71ccf0febe7955"


def validate(output_path: Path, text: str) -> str:
    """Re-read the written file and check it matches the expected bytes."""
    data = output_path.read_bytes()
    if data != text.encode("utf-8"):
        raise ValueError("written bytes do not match entry text")
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError(f"sha256 mismatch: got {digest}")
    if len(ENTRY) != 120:
        raise ValueError(f"entry must be 120 characters, got {len(ENTRY)}")
    return digest


def main() -> None:
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    text = ENTRY + "\n"
    output_path.write_text(text, encoding="utf-8")
    digest = validate(output_path, text)
    print(f"Wrote {len(text.encode('utf-8'))} bytes to {output_path}")
    print(f"sha256: {digest}")


if __name__ == "__main__":
    main()
