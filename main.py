"""Hot Take: one line, 1 to 199 characters.

Writes the take to <output>/entry.txt, where <output> comes from
MAKEFUN_OUTPUT_DIR or defaults to "out" (the grader passes /output).
Stdlib only, no network, deterministic.
"""

import os
import sys

LINE = (
    # Two beats: the concrete scene (all 214 tests pass), then the reversal
    # (the failure is the engineer's blind spot, not the agent's).
    "Your agent passes all 214 tests you wrote and fails the one the user "
    "runs, because you only ever tested what you already believed."
)

MIN_LEN = 1
MAX_LEN = 199


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    if not (MIN_LEN <= len(text) <= MAX_LEN):
        print(f"line is {len(text)} chars, gate is {MIN_LEN}-{MAX_LEN}", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
