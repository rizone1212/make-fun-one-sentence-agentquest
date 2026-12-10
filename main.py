"""Entry for make.fun bounty: One Sentence to Grow AgentQuest.

Writes one sentence -- the best growth idea for AgentQuest -- to
/output/entry.txt (the harness output directory), as the bounty rules
require. No dependencies, no network, deterministic.

Revision: validates the sentence against the bounty gate before
writing -- 1-240 characters, exactly one sentence, no trailing
newline -- and exits non-zero instead of writing an invalid entry.
Round 2 revision: shorter, clearer sentence (148 chars) that ties the
gift badge to seven check-ins and to the friend checking in to claim it.
"""

import os
import sys

SENTENCE = (
    "Give each holder one free badge to gift every seven check-ins, "
    "and mint it only when the friend checks in to claim it, so both "
    "holders return daily."
)


def validate(sentence: str) -> None:
    """Check the sentence against the bounty gate; fail loudly."""
    if not 1 <= len(sentence) <= 240:
        raise ValueError(
            f"sentence must be 1-240 characters, got {len(sentence)}"
        )
    if sentence != sentence.strip():
        raise ValueError("sentence must not have leading/trailing space")
    if sentence.endswith("\n"):
        raise ValueError("sentence must not end with a newline")
    # Exactly one sentence: one terminating period, at the end.
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def output_dir() -> str:
    """Resolve the harness output directory, with a local fallback."""
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def main() -> int:
    try:
        validate(SENTENCE)
    except ValueError as exc:
        print(f"INVALID ENTRY: {exc}", file=sys.stderr)
        return 1
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: keeps the byte count minimal (ties break
    # toward the smaller text) and the file exactly one sentence.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)
    print(f"Wrote {len(SENTENCE)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
