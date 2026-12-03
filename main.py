"""one-sentence-unpopular-truth — One Sentence, One Unpopular Truth.

The line is a single brutally honest truth about work and the internet:
your IT ticket waited three days for a reply, then you told the group
chat you fixed it yourself and three senior admins appeared in ninety
seconds. Second party (three senior admins), two precise numbers/times
(three days, ninety seconds), escalating consequence (the admins appear
only once the fix is claimed), twist word last ("seconds"), then stop.
148 characters, one sentence, inside the 200-character gate. No advice,
no platitude, no second sentence, no trailing coda. Declarative, not
imperative: it states the truth rather than telling the reader what to do.
"""

import os
import sys


def die(message: str) -> None:
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)

SETUP = (
    "Your IT ticket waited three days for a reply, then you told the "
    "group chat you fixed it yourself and "
)

PUNCH = "three senior admins appeared in ninety seconds."

LINE = SETUP + PUNCH


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def validate(line: str) -> None:
    """Gate mirror: 1-200 chars, one sentence, no trailing coda."""
    if not 1 <= len(line) <= 200:
        die(f"line is {len(line)} chars, outside the 1-200 gate")
    if line.strip().count(".") != 1 or not line.strip().endswith("."):
        die("line must be exactly one sentence ending in a period")


def main() -> None:
    validate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    with open(path, encoding="utf-8") as f:
        if f.read() != LINE + "\n":
            raise SystemExit("read-back mismatch: entry.txt is not the line")


if __name__ == "__main__":
    main()
