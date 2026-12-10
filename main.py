"""The funniest one-line excuse for being late (max 120 chars).

Writes exactly one line as UTF-8 text to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Deterministic: stdlib only, no randomness,
no clock, no network. Atomic write (temp file + os.replace, chmod 0644).
"""

import os

LINE = "My shadow got stuck in traffic, so I had to wait for it - I can't show up anywhere without it."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)


if __name__ == "__main__":
    main()
