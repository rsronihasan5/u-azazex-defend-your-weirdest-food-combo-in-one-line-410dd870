#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line - make.fun entry.

Writes one defended food-combination line to /output/entry.txt.
Standard library only. Deterministic: the same line on every run.

The line (178 characters):
    Soy sauce on vanilla ice cream is salted caramel that skipped the
    branding meeting: the salt wakes the vanilla up and the umami makes
    the spoonful taste deliberate, not deranged.
"""

import os
import shutil
import sys

ENTRY = (
    "Soy sauce on vanilla ice cream is salted caramel that skipped the "
    "branding meeting: the salt wakes the vanilla up and the umami makes "
    "the spoonful taste deliberate, not deranged."
)


def main() -> int:
    # Gate, enforced inside the program: 1-199 characters, not only whitespace.
    if not 1 <= len(ENTRY) <= 199:
        print(f"gate failed: entry is {len(ENTRY)} characters", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("gate failed: entry is only whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Best-effort clean of the output directory's contents, never the
    # directory itself; a stale file we cannot remove must not fail the run.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        try:
            if os.path.isdir(path) and not os.path.islink(path):
                shutil.rmtree(path)
            else:
                os.unlink(path)
        except OSError as exc:
            print(f"warning: could not remove stale {path}: {exc}", file=sys.stderr)

    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Self-check: re-read what was written and confirm it is the entry.
    with open(target, encoding="utf-8") as f:
        if f.read() != ENTRY:
            print("self-check failed: entry.txt does not match ENTRY", file=sys.stderr)
            return 1
    print(f"wrote {len(ENTRY)} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
