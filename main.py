#!/usr/bin/env python3
"""One Sentence: The Lie You Tell Yourself Every Morning."""

import os
import re
import sys


TEXT = "I'll eat breakfast at my desk, I tell myself, knowing it's three bites of toast over the sink."


def validate(text):
    """Gate: 1 <= len <= 240, non-blank, single sentence ending with period."""
    length = len(text)
    if not (1 <= length <= 240):
        sys.exit(f"Length {length} outside 1..240")
    if not text.strip():
        sys.exit("TEXT is blank after strip")
    rest = text[:-1]
    if re.search(r'[.!?]', rest):
        sys.exit("TEXT contains multiple sentence-ending punctuation marks")


def candidate_output_dirs():
    """Yield candidate output directories in priority order."""
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        yield env
    if os.path.isdir("/output"):
        yield "/output"
    yield "./output"


def main():
    validate(TEXT)

    for d in candidate_output_dirs():
        try:
            os.makedirs(d, exist_ok=True)
            test_path = os.path.join(d, ".makefun_write_test")
            with open(test_path, "w") as f:
                f.write("ok")
            os.remove(test_path)
            output_dir = d
            break
        except (OSError, PermissionError):
            continue
    else:
        sys.exit("Cannot create any output directory")

    entry_path = os.path.join(output_dir, "entry.txt")
    content = TEXT + "\n"
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(content)

    char_count = len(TEXT)
    byte_count = len(content.encode("utf-8"))
    print(TEXT)
    print(f"Written: {entry_path} ({char_count} chars, {byte_count} bytes)")


if __name__ == "__main__":
    main()
