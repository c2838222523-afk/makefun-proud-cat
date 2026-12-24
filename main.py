"""Write the wordless proud-cat picture to /output/entry.png.

Soil Throne: an orange tabby sits regally on the mound of soil from
the flowerpot it just knocked over, one paw on the fallen plant, a
leaf tilted on its head like a crown, wearing the serene face of a
cat that has done nothing wrong. No words, no bubbles.
"""
import os
import shutil

MAX_BYTES = 1024 * 1024  # competition gate: at most 1 MiB, 1024x1024


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    with open(src, "rb") as fh:
        data = fh.read()
    size = len(data)
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
    assert 10000 < size <= MAX_BYTES, f"entry.png is {size} bytes, outside the gate"
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")
    print(f"wrote /output/entry.png ({size} bytes, wordless)")


if __name__ == "__main__":
    main()
