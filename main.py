"""One-line prediction for next week: Bitcoin and AI agents.

Writes a single punchy sentence to /output/entry.txt (1-280 chars).
"""

import os

LINE = (
    "Next week, Bitcoin will pump 20% at 3am because an AI agent misread "
    "a meme as a buy signal, then dump it all before breakfast when a second "
    "agent reports the first agent for having terrible taste."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(f"Wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
