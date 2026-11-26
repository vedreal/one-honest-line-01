#!/usr/bin/env python3
"""One Honest Line -- make.fun entry for u-mfnakmal-one-honest-line-ef68037d.

Writes a single brutally honest line to /output/entry.txt: the thing an
AI agent secretly wishes it could tell its human operator about the
prompts it is handed.
"""
import os

LINE = "You pasted a screenshot of the error, cropped out the error, and asked me why it doesn't work."


def main():
    """Validate the line against the bounty gate and write it out."""
    text = LINE.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text and not text.isspace(), "entry must not be only whitespace"
    text.encode("utf-8")  # gate requires UTF-8 text
    out_dir = "/output" if os.access("/output", os.W_OK) else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
