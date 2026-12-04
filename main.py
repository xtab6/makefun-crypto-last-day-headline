"""The Headline From Crypto's Last Day -- make.fun entry.

Writes one newspaper headline to /output/entry.txt: the obituary
crypto gets on its last day. The headline is a fixed string: no
network, no randomness, no input files.
"""

import os

HEADLINE = (
    "OBITUARY: CRYPTOCURRENCY, 2009\u20132026 \u2014 Survived by 40,000 "
    "worthless tokens, one unopened wallet, and a man still shouting "
    "'BUY THE DIP' at an empty exchange."
)


def main():
    # Sealed gate: /output/entry.txt must be UTF-8 text of 1 to 200
    # characters, not only whitespace. Refuse to write anything the
    # scorer would mark invalid instead of failing silently.
    if not 1 <= len(HEADLINE) <= 200 or not HEADLINE.strip():
        raise SystemExit("headline violates the 1-200 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clean only the contents of the output folder, never the folder
    # itself: the grader mounts it, and removing it fails the run.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(HEADLINE)
    # The grader may read the output as another user: make it readable
    # by everyone, then read it back and refuse a mismatch instead of
    # reporting success on a half-written file.
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as f:
        if f.read() != HEADLINE:
            raise SystemExit("read-back mismatch on entry.txt")


if __name__ == "__main__":
    main()
