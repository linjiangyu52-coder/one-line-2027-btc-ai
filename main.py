"""One Line, 2027: The Bold Bitcoin and AI Call — entry program.

The grader runs this file with Python 3 (standard library only, no
network) and expects exactly one text at /output/entry.txt: UTF-8,
1 to 180 characters, not only white space, a single line.

The prediction itself ships in this repository as entry.txt. This
program copies it to the required output location and checks the
competition's limits first, so the run is deterministic: the same
input always produces the same output.
"""

import hashlib
import os
import shutil
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
OUTPUT_DIR = "/output"
OUTPUT = os.path.join(OUTPUT_DIR, "entry.txt")
MIN_CHARS = 1
MAX_CHARS = 180


def main():
    with open(SOURCE, "r", encoding="utf-8") as f:
        text = f.read()
    line = text.strip()
    if len(line) < MIN_CHARS or len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, outside the 1-180 limit"
        )
    if not line:
        raise ValueError("entry is only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    # The brief asks for one sentence, so exactly one terminal mark,
    # sitting at the very end of the line.
    terminators = sum(line.count(c) for c in ".!?")
    if terminators != 1 or line[-1] not in ".!?":
        raise ValueError("entry must be exactly one sentence")
    # The brief asks for a prediction about Bitcoin and AI in 2027:
    # all three must appear in the line, or it is off-brief.
    lowered = line.lower()
    if "bitcoin" not in lowered and "btc" not in lowered:
        raise ValueError("entry must mention Bitcoin")
    if "ai" not in lowered.split():
        raise ValueError("entry must mention AI")
    if "2027" not in line:
        raise ValueError("entry must mention 2027")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    with open(OUTPUT, "r", encoding="utf-8") as f:
        copied = f.read()
    if copied != text:
        raise ValueError("copied output does not match the source text")
    digest = hashlib.sha256(copied.encode("utf-8")).hexdigest()
    print(f"wrote {OUTPUT}: {len(line)} characters, sha256 {digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
