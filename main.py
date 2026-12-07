#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke — u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a.

Writes exactly one AI-agent joke to /output/entry.txt.
The line is a fixed string: the joke is the entry, and the program's job
is to deliver it byte-for-byte, every run, with nothing added.
"""

import os

LINE = (
    "I told my agent to keep it brief, so it wrote a 4,000-word apology "
    "for being too verbose."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
