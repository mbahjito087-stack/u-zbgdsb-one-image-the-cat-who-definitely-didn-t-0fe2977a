#!/usr/bin/env python3
"""Copy the bundled picture to /output/entry.png.

The image: an orange tabby sitting beside a teal sofa it swears it
never touched, while torn fabric, burst stuffing and a nest of orange
fur on the cushion tell the real story.
"""

import shutil
import struct
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576  # 1 MiB gate
MAX_SIDE = 1024


def check_png(path: Path) -> tuple[int, int]:
    """Fail loudly if the bundled picture would miss the gate."""
    data = path.read_bytes()
    if not data.startswith(PNG_SIGNATURE):
        raise SystemExit(f"{path} is not a PNG")
    if len(data) > MAX_BYTES:
        raise SystemExit(f"{path} is {len(data)} bytes, over the 1 MiB gate")
    # IHDR is the first chunk: width and height are big-endian uint32s
    # right after the signature, chunk length and chunk type.
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        raise SystemExit(f"{path} is {width}x{height}, over 1024x1024")
    return width, height


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    width, height = check_png(source)
    target = Path("/output/entry.png")
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)
    print(f"wrote {target} ({width}x{height}, {target.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
