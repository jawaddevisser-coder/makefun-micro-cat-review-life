"""Your Cat's One-Line Review of Your Life Choices.

A small stdlib-only program. It writes a single line -- the review a cat
would write about its human's life choices -- to /output/entry.txt.

The line is fixed text, chosen once and written verbatim. There is no
randomness, no network access and no input: the program is deterministic,
so every run produces the same bytes.
"""

import os
import sys

# The review itself. One line, well under the 199-character gate.
REVIEW = (
    "One star. He left a perfectly good sunbeam to sit in traffic for a "
    "boss who doesn't know his name, then came home and asked ME for comfort."
)

MAX_CHARS = 199


def resolve_output_path():
    """Pick where entry.txt goes, in order of preference.

    1. $MAKEFUN_OUTPUT_DIR/entry.txt when the variable is set.
    2. /output/entry.txt, the harness's standard location.
    3. entry.txt beside this script, as a last resort.

    Only the file path is ever created or written; the /output directory
    itself is never removed, renamed or chmodded by this program.
    """
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env_dir:
        # A relative directory from the environment is resolved against
        # the current working directory, so the candidate is absolute.
        candidates.append(os.path.join(os.path.abspath(env_dir), "entry.txt"))
    candidates.append(os.path.join(os.sep, "output", "entry.txt"))
    candidates.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"))
    return candidates


def write_entry():
    """Write REVIEW to the first writable candidate path.

    Each candidate is tried in turn and an OSError on one simply moves on
    to the next. If none of them can be written, the error is reported and
    the program exits non-zero.
    """
    text = REVIEW
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("review must be 1 to 199 characters, got %d" % len(text))
    if text != text.strip() or "\n" in text:
        raise ValueError("review must be a single non-blank line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("review must not contain control characters")

    errors = []
    for path in resolve_output_path():
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(text + "\n")
            # Read the file back and confirm it holds exactly what we wrote.
            with open(path, "r", encoding="utf-8", newline="") as handle:
                if handle.read() != text + "\n":
                    raise OSError("verify failed after writing %s" % path)
            return path
        except OSError as exc:
            errors.append("%s: %s" % (path, exc))
    raise OSError("could not write entry.txt anywhere: " + "; ".join(errors))


def main():
    try:
        path = write_entry()
    except (OSError, ValueError) as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1
    print("wrote %d characters to %s" % (len(REVIEW), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
