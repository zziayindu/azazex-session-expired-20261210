"""Write one funny, painful expired-session line to the output path."""

import os
import sys

LINE = "Your session has expired. Please log in again \u2014 your unsaved work has already left, and it took the dog."


def main() -> int:
    if len(LINE) > 199 or not LINE.strip():
        return 1
    path = os.environ.get("OUTPUT_PATH")
    if not path:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
        path = os.path.join(out_dir, "entry.txt") if out_dir else "/output/entry.txt"
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    if os.path.exists(path):
        try:
            os.chmod(path, 0o644)
        except OSError:
            pass
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
