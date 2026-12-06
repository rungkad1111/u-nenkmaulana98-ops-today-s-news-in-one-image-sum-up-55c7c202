"""The World in One Day - Monday, 7 December 2026.

Copies the pre-rendered entry.png (1024x1024, drawn by render.py from
audited news data of 7 December 2026) to the output directory.
Python 3, standard library only, no network, deterministic.
The PNG is committed in the repository, so the run is byte-identical
every time.
"""

import os
import shutil
import sys


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
