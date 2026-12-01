"""Pets Complain: One Line, One Laugh.

A cat complains about its human. One line, deterministic, stdlib only.
Writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

LINE = "I slept on your keyboard to help you work, and you moved me to the chair like I was the interruption."
# Gate: entry.txt must be 1-140 UTF-8 characters; this line is 101.

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
