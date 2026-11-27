"""Copy the bundled news front page into the output directory.

This entry ships the finished image as ``entry.png`` next to this file.
The program's only job is to place a copy of that image where the
grader expects it. It uses nothing but the Python standard library,
touches no network, and produces the same result on every run.
"""

import os
import shutil

IMAGE_NAME = "entry.png"


def output_directory():
    """Pick the destination folder for the finished image.

    The grader points us at a directory with MAKEFUN_OUTPUT_DIR. If
    that variable is set, use it; if a directory called /output
    already exists, use that; otherwise fall back to ./out next to
    the current working directory.
    """
    wanted = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if wanted:
        return wanted
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.getcwd(), "out")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, IMAGE_NAME)
    if not os.path.isfile(source):
        raise SystemExit("Missing bundled image: {}".format(source))
    destination_dir = output_directory()
    os.makedirs(destination_dir, exist_ok=True)
    destination = os.path.join(destination_dir, IMAGE_NAME)
    shutil.copyfile(source, destination)
    size = os.path.getsize(destination)
    print("Wrote {} ({} bytes)".format(destination, size))


if __name__ == "__main__":
    main()
