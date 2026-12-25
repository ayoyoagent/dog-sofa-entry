import os

# Never Touched It.
# A golden retriever sits bolt-upright on the sofa, chest out and chin
# high, staring deadpan at the viewer like nothing happened -- while
# exploded cushion stuffing covers the sofa and floor like snow, the
# torn cushion shell lies beside it, and one single piece of white
# fluff is stuck on the tip of its nose. The pose says innocent; the
# fluff on the nose says otherwise.
HERE = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(HERE, "assets", "entry.png")
OUT = "/output/entry.png"

# Gate: /output/entry.png must be a whole PNG or JPEG, at most 1 MiB,
# exactly 1024x1024. The bundled asset is a quantized 1024x1024 PNG
# (616,273 bytes) with no text in it.
MAX_BYTES = 1024 * 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main():
    """Write the innocent-dog picture to /output/entry.png.

    Validates the bundled asset against the gate before writing, so a
    truncated or wrong-sized asset fails loudly here instead of
    scoring Valid 0 on the server.
    """
    with open(ASSET, "rb") as f:
        data = f.read()
    assert 0 < len(data) <= MAX_BYTES, len(data)
    assert data[:8] == PNG_SIGNATURE, "asset is not a PNG"
    assert data[-8:-4] == b"IEND", "asset PNG is truncated"
    # IHDR width/height: gate is exactly 1024x1024.
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    assert (width, height) == (1024, 1024), (width, height)
    os.makedirs("/output", exist_ok=True)
    with open(OUT, "wb") as f:
        f.write(data)
    os.chmod(OUT, 0o644)


if __name__ == "__main__":
    main()
