"""Write the one-sentence excuse to entry.txt in OUTPUT_DIR (default /output)."""

import os

LINE = "We're sorry, we were mid-argument over whose turn it was to be the front-door key when the wind slammed the door and settled it for us."


def main() -> None:
    # The bounty asks for a single sentence within 200 characters.
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert len(LINE) <= 200, f"entry is {len(LINE)} chars, limit is 200"

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # newline="\n" keeps the trailing LF byte-identical on every platform.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
