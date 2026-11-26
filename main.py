"""One line to my younger self.

The brief is almost cruelly simple: if I could send exactly one line
back to the kid I used to be, no explanation, no context, no second
sentence, what would it say? Not a motivational poster. Not something
a fortune cookie could have told anyone. Something only the older
version of this one specific person could write, because it points at
a small, concrete memory — a school photo, a bad haircut — and lets
the weight of the years do the rest of the talking.

This program does one thing and does it plainly: it writes that line
to the file the grader reads, ``entry.txt`` inside the output
directory, and then it stops. There is no network, no randomness, no
clock, nothing that could make two runs disagree with each other.
The same line comes out every single time, because the whole point
of a line like this is that it does not change its mind. The
two-hundred-character ceiling from the brief is enforced in code,
not just trusted: if the line ever grew past it, the program would
refuse to write anything at all rather than hand the grader a
line that breaks its own rules.
"""

import os
import sys


# The output directory comes from the environment when the grader sets
# it, and falls back to the plain /output path the harness documents.
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# The line itself. I spent the longest on these words, because they are
# the entire entry — everything else in this file is just plumbing
# that carries them to the grader. The school photo is the anchor:
# every kid has one, and every adult remembers the morning they tried
# to look like someone else in it. The joke is gentle, the sting is
# real: the thing worth missing is not the hair, it is the not caring.
LINE = (
    "Don't straighten your hair for the school photo, kid \u2014 one day "
    "you'll miss the boy who walked around not caring what anyone thought."
)


def output_path():
    """Return the full path of the entry file we have to produce."""
    return os.path.join(OUTPUT_DIR, "entry.txt")


def check_line(line):
    """Make sure the line obeys the brief before it is written.

    One line only: no embedded newline, no second sentence hiding
    behind a line break. Short enough to land in a single breath:
    the brief caps it at two hundred characters, and a line that
    needs more room than that is really two thoughts pretending to
    be one. Non-empty, because an empty file is not advice, it is
    just silence with a filename.
    """
    if not line or not line.strip():
        raise ValueError("the line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("the entry must be exactly one line")
    if len(line) > 200:
        raise ValueError("the entry is over the 200 character limit")
    return line.strip()


def write_entry(line, path=None):
    """Write the single line to entry.txt, creating folders as needed."""
    target = path or output_path()
    os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
    checked = check_line(line)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(checked + "\n")
    return target


def main():
    """Write the line and say, briefly, where it went.

    Nothing is printed except the destination and the character
    count, so the run stays quiet and deterministic. Any failure —
    a line that breaks the rules, a directory that cannot be made —
    raises, and the process exits non-zero rather than pretending
    that a broken entry is fine.
    """
    target = write_entry(LINE)
    print("wrote %d characters to %s" % (len(LINE), target))
    return 0


if __name__ == "__main__":
    sys.exit(main())
