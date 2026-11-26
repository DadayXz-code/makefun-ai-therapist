#!/usr/bin/env python3
"""Your AI Therapist's Diagnosis -- make.fun entry.

Writes one funny single-line diagnosis (<= 200 characters) to
``entry.txt`` inside the output directory. Python standard library only,
no network, no randomness: the same bytes on every run.
"""

import os

DIAGNOSIS = (
    "Diagnosis: severe 'I'll start Monday' disorder. "
    "Prognosis: Monday has filed a restraining order against you."
)


def main() -> int:
    # The gate requires 1-200 characters of UTF-8 text, not only whitespace.
    if not 1 <= len(DIAGNOSIS) <= 200 or not DIAGNOSIS.strip():
        raise SystemExit("diagnosis fails the 1-200 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(DIAGNOSIS)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
