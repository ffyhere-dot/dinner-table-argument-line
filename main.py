"""Write the competition entry: one unpopular food opinion that starts a
dinner-table argument.

The line is a single sentence in a dinner guest's own voice -- someone who
has sat through six years of a bland family casserole, quietly fixing it
with the salt shaker under the table, and has finally decided to say out
loud that grandmother's "secret recipe" is just salt. It is kept well
inside the 180-character gate so the entry is judged on the joke, not on
its length. A runtime check enforces that gate before anything is
written: the line must be 1-180 characters of non-blank UTF-8 text, or
the run fails loudly instead of producing a bad entry file.
"""

import os

ENTRY = "Your grandmother's secret recipe isn't secret, it's just salt, and I've been quietly fixing her bland casserole with the shaker under the table for six years."


def validate_entry(text: str) -> None:
    """Reject an entry that would fail the competition gate.

    The line must be 1-180 characters of non-blank UTF-8 text. Anything
    else means the entry was corrupted upstream, so abort instead of
    writing a file the judges would reject.
    """
    text.encode("utf-8")  # raises UnicodeEncodeError on non-encodable text
    if not 1 <= len(text) <= 180:
        raise SystemExit(f"entry must be 1-180 characters, got {len(text)}")
    if not text.strip():
        raise SystemExit("entry must not be blank or whitespace-only")


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
