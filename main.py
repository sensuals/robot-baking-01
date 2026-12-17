"""One Image: A Friendly Robot Trying to Bake Bread.

The entry picture ships beside this file as robot.png. A tiny kitchen
robot in a flour-dusted apron hoists a sourdough loaf several times its
own size; the loaf sags diagonally, one side peaked and the other
drooping, while the robot's knees buckle and one glowing eye squints
with pride. A white flour handprint marks its cheek.

Running this file copies that picture to /output/entry.png, byte for
byte, every time. No network, no randomness.
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent
PICTURE = HERE / "robot.png"
TARGET = Path("/output/entry.png")


PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
BYTE_LIMIT = 1024 * 1024
EDGE = 1024


def gate_ok(data):
    """Mirror the contest gate before writing anything out.

    The scorer wants a whole PNG, exactly 1024 by 1024, no larger
    than one mebibyte. The width and height live in the IHDR chunk
    right after the eight byte signature, big-endian, so they can be
    read without decoding a single pixel.
    """
    if len(data) > BYTE_LIMIT:
        return False
    if data[:8] != PNG_MAGIC or data[12:16] != b"IHDR":
        return False
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    return (width, height) == (EDGE, EDGE)


def load_picture():
    data = PICTURE.read_bytes()
    if not gate_ok(data):
        raise SystemExit("robot.png fails the 1024x1024 / 1 MiB gate")
    return data


def main():
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_bytes(load_picture())


if __name__ == "__main__":
    main()
