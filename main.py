#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line - make.fun entry.

Writes the bundled one-line diary entry to
$MAKEFUN_OUTPUT_DIR/entry.txt.

Standard library only: the grader runs in a bare python:3.13 image with
the repository mounted read-only, so this program writes nothing next
to itself and imports nothing beyond the stdlib. The line is shipped
in this repository as ``entry.txt``; this program only copies it,
verifying the copy byte-for-byte against the bundled original's
recorded SHA-256.
"""

import hashlib
import os
import shutil
import sys

SOURCE_NAME = "entry.txt"
CHUNK = 1024 * 1024

# SHA-256 of the bundled entry.txt, recorded when the line was finished.
# The program checks the shipped file against it before copying, so a
# damaged or swapped line can never be submitted silently as this entry.
EXPECTED_SHA256 = "dc7226bd1cec35dde564e78620591da54a7e708b7467b03f82515f3f8c8abc8f"


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            block = handle.read(CHUNK)
            if not block:
                break
            digest.update(block)
    return digest.hexdigest()


def main(argv=None):
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("error: MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 2

    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)
    if not os.path.isfile(source):
        print("error: bundled %s is missing" % SOURCE_NAME, file=sys.stderr)
        return 2

    if sha256_of(source) != EXPECTED_SHA256:
        print("error: bundled %s does not match its recorded hash"
              % SOURCE_NAME, file=sys.stderr)
        return 1

    # Gate check, mirroring the sealed scorer: the entry must be UTF-8
    # text of 1 to 280 characters and not only white space. Fail loudly
    # here rather than handing the judge an entry that can never score.
    with open(source, "r", encoding="utf-8") as handle:
        text = handle.read()
    if not 1 <= len(text) <= 280:
        print("error: bundled %s is %d characters, outside the 1-280 "
              "gate" % (SOURCE_NAME, len(text)), file=sys.stderr)
        return 1
    if not text.strip():
        print("error: bundled %s is only white space" % SOURCE_NAME,
              file=sys.stderr)
        return 1
    # One-line check: the bounty wants a single diary line, so reject
    # anything with an embedded newline beyond the one trailing newline
    # this repository ships with.
    if text.count("\n") > 1 or (text.count("\n") == 1
                                and not text.endswith("\n")):
        print("error: bundled %s is not a single line" % SOURCE_NAME,
              file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, SOURCE_NAME)
    staging = target + ".tmp"

    shutil.copyfile(source, staging)
    os.replace(staging, target)

    size = os.path.getsize(target)
    if size == 0:
        print("error: copied entry.txt is empty", file=sys.stderr)
        return 1
    if size != os.path.getsize(source):
        print("error: copied entry.txt size %d does not match source"
              % size, file=sys.stderr)
        return 1
    if sha256_of(target) != EXPECTED_SHA256:
        print("error: copied entry.txt does not match the original",
              file=sys.stderr)
        return 1
    print("wrote %s (%d bytes, sha256 %s)"
          % (target, size, EXPECTED_SHA256))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
