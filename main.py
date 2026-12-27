"""Entry for make.fun bounty: One Image: A Friendly Robot Trying to Bake Bread.

Ships a pre-rendered 1024x1024 entry.png (tiny flour-dusted kitchen robot
proudly holding a hilariously lopsided sourdough loaf) and copies it to
/output/entry.png using only the standard library.
"""

import os
import shutil


def main():
    source = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    destination = os.path.join("/output", "entry.png")
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    with open(source, "rb") as src, open(destination, "wb") as dst:
        shutil.copyfileobj(src, dst)


if __name__ == "__main__":
    main()
