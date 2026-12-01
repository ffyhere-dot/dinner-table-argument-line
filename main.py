"""Write the competition entry: one unpopular food opinion that starts a
dinner-table argument.

The line is a single sentence in a dinner guest's own voice -- someone who
has sat through six years of a bland family casserole, quietly fixing it
with the salt shaker under the table, and has finally decided to say out
loud that grandmother's "secret recipe" is just salt. It is kept well
inside the 180-character gate so the entry is judged on the joke, not on
its length.
"""

import os

ENTRY = "Your grandmother's secret recipe isn't secret, it's just salt, and I've been quietly fixing her bland casserole with the shaker under the table for six years."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
