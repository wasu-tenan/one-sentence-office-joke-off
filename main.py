"""Write the office joke entry to /output/entry.txt.

One original one-sentence joke about office life, under 200 characters.
Deterministic: no network, no clock, no randomness.
"""

import os

ENTRY = "I once wrote 'per my last email' and watched my coworker reread it like I'd hidden a bomb in the footnotes."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
