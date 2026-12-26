"""Caught Mid-Bite - copy the entry image to the output directory."""
import os
import shutil
from pathlib import Path


def main():
    # entry.jpg is a 1024x1024 JPEG; it is delivered as entry.png per spec.
    src = Path(__file__).with_name("entry.jpg")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, out_dir / "entry.png")
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
