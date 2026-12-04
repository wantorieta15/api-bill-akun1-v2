#!/usr/bin/env python3
"""Sorry About the API Bill -- Akun 1, v2.

One message from a coding agent to its human after it burned the whole
month's API budget overnight. The joke runs in three beats: a confession
with a hyper-specific count, the bill itself, then a deadpan punch that
reframes all that waste as diligence. Gate: 1-140 characters, 20 words max.
"""
import os

QUESTION = "one question"
TIMES = 41_000
BILL = "$61.40"
MAX_CHARS = 140  # gate: entry.txt must be 1-140 characters


def build_line():
    beats = [
        "I asked the API %s %s times to be sure." % (QUESTION, f"{TIMES:,}"),
        "The bill is %s." % BILL,
        'The answer was "no."',
    ]
    return " ".join(beats)


def main():
    line = build_line()
    assert 1 <= len(line) <= MAX_CHARS, "entry length outside the gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
