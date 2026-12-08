#!/usr/bin/env python3
"""Entry for make.fun bounty: One-Shot TypeScript Prompt Formula.

Writes a reusable one-shot prompt formula for TypeScript work to
/output/entry.txt (falling back to output/entry.txt when the absolute
path is not writable). The gate requires UTF-8 text of 1-1000
characters, not only whitespace.
"""

import os

# The formula: contract first, hard typing/error rules with no escape
# hatches, full-file delivery with tests, and a four-command proof gate
# (typecheck, lint, test, build) the agent must pass and show before it
# may call the app shipped. Placeholders {APP}/{USERS}/{STACK} adapt it
# to any project. 999 characters, inside the 1-1000 gate.
ENTRY = """You are a staff TypeScript engineer. Build {APP} for {USERS} on {STACK} in one pass.

CONTRACT FIRST: restate the spec as (1) typed inputs/outputs, (2) invariants, (3) failure modes. Implement only that contract - no extras or TODOs.

RULES: strict:true; never any, @ts-ignore, non-null assertions or unchecked casts; narrow unknown at every boundary (I/O, network, env) via discriminated unions and zod schemas. Errors are values: return Result<T, E>; throw only at top level; handle every rejection. Pure functions first, effects at the edges. No new dependency without one line justifying it.

DELIVER full files, never snippets: src/, tests for the happy path, every failure mode and boundary case, README with run commands.

PROVE IT before saying done: run and paste output of npx tsc --noEmit, npm run lint, npm test, npm run build. Any failure: fix the cause, rerun all four. End with files changed, 3 design bullets, known limits. Ambiguous? State your assumption in one line, then proceed."""

MIN_CHARS = 1
MAX_CHARS = 1000


def validate(text: str) -> None:
    """Enforce the competition gate: 1-1000 chars, not blank, no controls."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(text)} chars, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    # Control characters (tab, NUL, ESC, ...) have no place in a prompt a
    # developer pastes into a chat box; newlines are the only exception.
    for ch in text:
        if ord(ch) < 32 and ch != "\n":
            raise ValueError(f"entry contains control character U+{ord(ch):04X}")


def output_path() -> str:
    """Prefer /output/entry.txt; fall back to a local output/ dir."""
    preferred = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(preferred, "a", encoding="utf-8"):
            pass
        return preferred
    except OSError:
        os.makedirs("output", exist_ok=True)
        return os.path.join("output", "entry.txt")


def main() -> None:
    validate(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Re-read the file and re-validate what actually landed on disk.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    validate(written)
    assert written == ENTRY, "written entry differs from ENTRY"
    print(f"wrote {len(ENTRY)} chars to {path} (verified)")


if __name__ == "__main__":
    main()
