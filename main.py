#!/usr/bin/env python3
"""Entry for make.fun competition u-pucuys-hot-take-adf310bb.

Writes one line to /output/entry.txt: a hot take on AI coding agents.
The claim is a diagnostic a working engineer can check in one glance:
when the diff an agent returns is longer than the prompt that asked for
it, the human did not delegate the work — the decisions that made the
diff that long were the agent's, not theirs. Delegating the typing is
the pitch; delegating the understanding is what actually happens, and
understanding was the job.

Fully deterministic: one fixed string, no network, no randomness, no
clock, no environment input. Every run writes byte-identical output.
"""

import os

# The gate allows 1 to 199 characters of UTF-8 text; refuse to write
# anything outside it rather than submit an invalid entry.
MAX_CHARS = 199

LINE = (
    "A diff longer than your prompt means you didn't delegate the work, "
    "you delegated the understanding."
)


def main() -> None:
    if not LINE.strip() or len(LINE) > MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(LINE)}"
        )
    # One sentence on one line: no newline, exactly one full stop.
    if "\n" in LINE or LINE.count(".") != 1:
        raise ValueError("entry must be a single sentence on one line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
