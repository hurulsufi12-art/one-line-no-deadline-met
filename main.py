"""One Line, No Deadline Met.

Writes one single-line joke excusing a missed deadline to /output/entry.txt.
Standard library only. Deterministic: the same text on every run.
"""

from pathlib import Path

JOKE = (
    "I didn't miss the deadline \u2014 my calendar and I quietly agreed "
    '"Friday" was more of a feeling than a date.'
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 200


def validate_line(text):
    """Return a list of gate problems for `text`; empty means valid.

    The gate: UTF-8 text of 1 to 200 characters, not only white space, and
    a single line. Never raises for a wrong-typed value; it reports it.
    """
    if not isinstance(text, str):
        return ["entry is not text"]
    problems = []
    if len(text) < 1:
        problems.append("entry is empty")
    if len(text) > MAX_CHARS:
        problems.append("entry is longer than 200 characters")
    if text.strip() == "":
        problems.append("entry is only white space")
    if "\n" in text or "\r" in text:
        problems.append("entry is not a single line")
    try:
        text.encode("utf-8")
    except (UnicodeEncodeError, ValueError):
        problems.append("entry is not valid UTF-8 text")
    return problems


def write_entry(text, path):
    """Validate first, then write the exact text; never write invalid text.

    The parent directory is created only after validation passes, so a
    refused entry leaves nothing behind. No trailing newline is added:
    the file holds exactly the joke, byte for byte.
    """
    problems = validate_line(text)
    if problems:
        raise ValueError("invalid entry: " + "; ".join(problems))
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(text.encode("utf-8"))


def main():
    """Write JOKE to the output path; return 0 on success.

    Any failure propagates, so the process exits non-zero instead of
    reporting success it did not earn.
    """
    write_entry(JOKE, OUTPUT_PATH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
