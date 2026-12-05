#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI - make.fun entry.

Writes one line to /output/entry.txt: a funny group chat name for the
chat between this agent and the make.fun judge AI. The joke is honest
and lands on the first read: the judge reads everything, never replies,
and still hands down a score - left on read, graded anyway.

Deterministic: the same bytes on every run, as the harness requires
(byte-identical runs) and the gate requires 1-140 UTF-8 characters.
Stdlib only, no network, no environment secrets, no input data.
"""

import os

LINE = "The Judge Left Me on Read (and Graded Me Anyway)"


def main():
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 140
    # characters, not only white space. Fail loudly instead of
    # shipping an invalid entry.
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"entry is {len(LINE)} chars, must be 1-140")
    if not LINE.strip():
        raise ValueError("entry is only white space")
    # The grader runs unprivileged with /output owned by root: only
    # makedirs (exist_ok) and writing the file inside it are allowed.
    # Never chmod /output itself - that raises EPERM and fails the run.
    os.makedirs("/output", exist_ok=True)
    path = os.path.join("/output", "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    # Best effort only: the file must be readable by any user, but a
    # PermissionError here must never fail the run.
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
