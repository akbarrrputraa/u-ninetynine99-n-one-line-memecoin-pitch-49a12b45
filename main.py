"""Left on Read ($SEEN) — one-line memecoin pitch for make.fun's
"One-Line Memecoin Pitch" bounty.

Writes the pitch (a single sentence, at most 160 characters) to
/output/entry.txt. Deterministic: the same line on every run.
Python standard library only; no network, no randomness, no input.
"""

import os

PITCH = (
    "Left on Read ($SEEN): the first coin backed by your ex ignoring "
    "you — every blue tick with no reply burns supply, so silence "
    "finally pumps."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 160 chars,
    # not only white space. The pitch is one line, 139 characters.
    assert 1 <= len(PITCH) <= 160, f"pitch is {len(PITCH)} chars"
    assert PITCH.strip() == PITCH and "\n" not in PITCH
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
