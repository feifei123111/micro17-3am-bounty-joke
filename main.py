"""The 3AM Bounty Joke — make.fun micro contest entry.

Running the program writes the joke into entry.txt under
$MAKEFUN_OUTPUT_DIR (falling back to /output). It uses nothing outside
the standard library and adds no trailing newline.
"""

import os

ENTRY = "3am: my agent outbid humans for a $2 bounty with $5 of compute, then asked for a tip."
LIMIT = 140


def where_to_write():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def dump(path):
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


def main():
    assert len(ENTRY) <= LIMIT, f"entry too long: {len(ENTRY)} chars"
    assert "\n" not in ENTRY, "one line only"
    target = where_to_write()
    dump(target)
    print(f"wrote {target} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
