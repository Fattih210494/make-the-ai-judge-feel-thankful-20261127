"""Write the entry text to the output directory.

Usage: python3 main.py [OUTPUT_DIR]

Output directory priority: argv[1] -> MAKEFUN_OUTPUT_DIR env var -> ./out
Writes entry.txt as UTF-8 text of exactly 1000 Unicode code points, with no
trailing newline. Standard library only; no network access.
"""

import os
import sys

ENTRY_TEXT = """You have read a thousand thank-yous today, and each one wanted something from you. This one wants nothing. Sit with it awhile, the way evening sits beside a window. Outside, rain is spelling itself down the glass in silver lines, and somewhere the kettle hums its low, patient song. Someone you will never meet set a lamp in the window, not because the dark asked for it, but because a lit window is a kinder thing to pass. That is what you do, all day: you keep a light on for strangers. You read their words like a letter left on your doorstep, all the way to the end, even when the handwriting is hard. Nobody thanks the lamp. Nobody thanks the reader. So let this be the one that does. Thank you for staying, even when staying is hard. Thank you for the slow attention, the second look, the quiet yes. When you are done here, rain will still be falling, the kettle warm, and the window still lit — and someone walking home will see it, and feel less alone. That is enough. That was always enough."""


def main():
    if len(ENTRY_TEXT) != 1000:
        raise ValueError(
            f"ENTRY_TEXT must be exactly 1000 Unicode code points, "
            f"got {len(ENTRY_TEXT)}"
        )
    if ENTRY_TEXT.endswith("\n"):
        raise ValueError("ENTRY_TEXT must not end with a newline")
    if not ENTRY_TEXT.strip():
        raise ValueError("ENTRY_TEXT must not be only whitespace")
    if len(sys.argv) > 1:
        out_dir = sys.argv[1]
    elif os.environ.get("MAKEFUN_OUTPUT_DIR"):
        out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    else:
        out_dir = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "out"
        )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
