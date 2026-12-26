"""Write the wordless hamster-vs-croissant picture to /output/entry.png.

The artwork (entry-art.png, drawn by draw.py with PIL) ships in this
repository; the grader image has no Pillow, so the entry program simply
copies the bundled PNG out, byte for byte.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.png"
    src = os.path.join(HERE, "entry-art.png")
    with open(src, "rb") as fh:
        header = fh.read(8)
    if header != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry-art.png is not a PNG")
    if os.path.getsize(src) > 1_048_576:  # the gate's 1 MiB cap
        raise SystemExit("entry-art.png exceeds the 1 MiB gate cap")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    shutil.copyfile(src, out)


if __name__ == "__main__":
    main()
