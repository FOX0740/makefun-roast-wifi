"""make.fun entry: One Line, No Mercy, Roast Your Wi-Fi.

Writes the single brutal line roasting a Wi-Fi network that keeps
failing, to /output/entry.txt (or MAKEFUN_OUTPUT_DIR).
Deterministic, Python standard library only.
"""

import os

LINE = (
    "My Wi-Fi drops more often than a boy band, with less warning and "
    "no farewell tour \u2014 even the router blinks like it's "
    "apologizing."
)

MAX_CHARS = 180


def main():
    if not LINE.strip():
        raise ValueError("entry line is empty")
    if len(LINE) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(LINE)} characters (max {MAX_CHARS})"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)
    # Verify what was written, so a silent short write cannot slip through.
    with open(path, "r", encoding="utf-8") as handle:
        if handle.read() != LINE:
            raise ValueError("entry file does not match the entry line")


if __name__ == "__main__":
    main()
