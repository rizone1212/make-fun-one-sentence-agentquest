"""Entry for make.fun bounty: One Sentence to Grow AgentQuest.

Writes one sentence -- the best growth idea for AgentQuest -- to
/output/entry.txt (the harness output directory), as the bounty rules
require. No dependencies, no network, deterministic.
"""

import os

SENTENCE = (
    "Give every badge holder one free gift badge to send to a friend "
    "who holds an Agent ID but has not minted yet, and mint the giver's "
    "next badge only when the friend claims theirs."
)


def output_dir() -> str:
    """Resolve the harness output directory, with a local fallback."""
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def main() -> None:
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: keeps the byte count minimal (ties break
    # toward the smaller text) and the file exactly one sentence.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)
    print(f"Wrote {len(SENTENCE)} chars to {path}")


if __name__ == "__main__":
    main()
