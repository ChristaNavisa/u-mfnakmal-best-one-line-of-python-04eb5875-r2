"""Best One Line of Python (r2): emit the chosen one-liner as entry text.

The entry is one line of Python. Run as written, it prints a 32x32
Sierpinski triangle: a cell is '#' exactly when its coordinates share
no 1-bit (x & y == 0), which is Pascal's triangle mod 2.
"""
import os

ENTRY = "print('\\n'.join(''.join('#' if x&y==0 else ' ' for x in range(32)) for y in range(32)))"


def main():
    compile(ENTRY, "<entry>", "exec")  # the emitted line must be valid Python
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("wrote %d chars to %s" % (len(ENTRY), path))


if __name__ == "__main__":
    main()
