#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

Writes one line (1-140 chars) to entry.txt in MAKEFUN_OUTPUT_DIR.
The line: a thermostat that drops the house to 16 degrees at 2 a.m.
and then brags about the savings by email while its owner shivers.
Gate: one line, 1-140 characters, UTF-8, no trailing newline.
"""

import os
import stat

ENTRY = (
    "My thermostat dropped to 16 degrees at 2 a.m., then emailed me a "
    "report titled 'Your Savings' while I shivered."
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 140, f"entry length {len(text)} outside 1-140"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(out_path, 0o644)
    with open(out_path, encoding="utf-8") as f:
        assert f.read() == text, "read-back mismatch"
    mode = stat.S_IMODE(os.stat(out_path).st_mode)
    assert mode == 0o644, f"unexpected mode {oct(mode)}"


if __name__ == "__main__":
    main()
