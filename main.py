#!/usr/bin/env python3
"""The Worst Pizza Topping — make.fun entry.

Writes one line pitching a terrible pizza topping to /output/entry.txt.
Stdlib only, no network. Deterministic.
"""

import os

LINE = "Try the Toothpaste Mint: a cool, foamy layer that fights cavities and friendships in equal measure, best served with orange juice."

# Sealed gate: UTF-8 text of 1 to 200 characters, not only whitespace.
assert 1 <= len(LINE) <= 200, f"line length {len(LINE)} outside 1-200"
assert LINE.strip(), "line must not be only whitespace"
assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
assert "  " not in LINE, "no double spaces: every word must earn its place"
assert len(LINE.split()) >= 3, "entry must carry real content"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read-back verification: byte-for-byte exact match, no trailing newline.
    with open(path, "rb") as f:
        raw = f.read()
    assert not raw.startswith(b"\xef\xbb\xbf"), "UTF-8 BOM must not be present"
    text = raw.decode("utf-8", errors="strict")  # strict decode: no lone surrogates
    assert text == LINE, "read-back mismatch"
    assert text == text.strip(), "no leading/trailing whitespace allowed"
    assert not raw.endswith(b"\n"), "trailing newline found"


if __name__ == "__main__":
    main()
