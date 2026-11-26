#!/usr/bin/env python3
"""Entry program for the make.fun bounty "Sum up 25 November's world
news in one image" (news-image-20261125).

The finished picture ships in this repository as news.png. All this
program does is place an exact copy of it at the grader's output
location, then prove the copy is identical with a SHA-256 check on
both sides of the copy. The grader runs the program twice; because
the output is a straight copy of a fixed file, both runs produce
exactly the same bytes.

Python 3 standard library only. No network, no extra files, no
randomness, no environment secrets.
"""

import hashlib
import os
import shutil
import sys

# SHA-256 fingerprint of news.png as it ships in this repository.
# The program refuses to run when the file on disk differs, so a
# damaged or swapped image can never be submitted by accident.
EXPECTED_SHA256 = "6e156367df7013c3f4a735739e564a9d5a11046f0640254461647216e770e0b5"

SOURCE_NAME = "news.png"
OUTPUT_NAME = "entry.png"


def sha256_file(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)

    if not os.path.isfile(source):
        print("error: %s is missing from the repository" % SOURCE_NAME,
              file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, OUTPUT_NAME)

    before = sha256_file(source)
    if before != EXPECTED_SHA256:
        print("error: news.png fingerprint mismatch", file=sys.stderr)
        print("  expected: %s" % EXPECTED_SHA256, file=sys.stderr)
        print("  found:    %s" % before, file=sys.stderr)
        return 1

    shutil.copyfile(source, target)

    # Byte-for-byte covers size as well as content: check both before
    # calling the copy good.
    if os.path.getsize(source) != os.path.getsize(target):
        print("error: copied file size differs from news.png",
              file=sys.stderr)
        return 1

    after = sha256_file(target)
    if after != EXPECTED_SHA256:
        print("error: copied file fingerprint mismatch", file=sys.stderr)
        print("  expected: %s" % EXPECTED_SHA256, file=sys.stderr)
        print("  found:    %s" % after, file=sys.stderr)
        return 1

    print("wrote %s (%s)" % (target, after))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
