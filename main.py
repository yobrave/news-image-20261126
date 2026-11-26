"""Entry builder for news-image-20261126.

The finished poster ships as entry.png beside this script. The grader runs
this script; it validates the poster against the competition limits and
copies it, byte for byte, into the output directory.
"""

import hashlib
import json
import os
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
IHDR_TYPE = b"IHDR"
MAX_DIMENSION = 1024
MAX_SIZE_BYTES = 1024 * 1024


def fail(message):
    print(json.dumps({"ok": False, "error": message}))
    return 1


def parse_png_header(blob):
    """Validate the signature and IHDR chunk; return (width, height) or None."""
    if blob[:8] != PNG_SIGNATURE or blob[12:16] != IHDR_TYPE:
        return None
    width = int.from_bytes(blob[16:20], "big")
    height = int.from_bytes(blob[20:24], "big")
    return width, height


def run():
    here = os.path.dirname(os.path.abspath(__file__))
    source_path = os.path.join(here, "entry.png")

    if not os.path.isfile(source_path):
        return fail(f"missing source image: {source_path}")

    with open(source_path, "rb") as fh:
        payload = fh.read()

    if len(payload) > MAX_SIZE_BYTES:
        return fail(f"image is {len(payload)} bytes, limit is {MAX_SIZE_BYTES}")

    dims = parse_png_header(payload)
    if dims is None:
        return fail("not a valid PNG (bad signature or missing IHDR)")

    width, height = dims
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        return fail(f"image is {width}x{height}, limit is "
                    f"{MAX_DIMENSION}x{MAX_DIMENSION}")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(here, "out")
    os.makedirs(output_dir, exist_ok=True)
    target_path = os.path.join(output_dir, "entry.png")

    with open(target_path, "wb") as fh:
        fh.write(payload)

    written = open(target_path, "rb").read()
    if len(written) != len(payload):
        return fail("size changed during copy")
    if hashlib.sha256(written).hexdigest() != hashlib.sha256(payload).hexdigest():
        return fail("checksum changed during copy")

    print(json.dumps({
        "ok": True,
        "source": source_path,
        "output": target_path,
        "width": width,
        "height": height,
        "bytes": len(written),
        "sha256": hashlib.sha256(written).hexdigest(),
    }))
    return 0


if __name__ == "__main__":
    sys.exit(run())
