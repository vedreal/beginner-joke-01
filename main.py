"""One-Liner Laughs: A Beginner's Joke Bounty entry.

Writes a single funny one-liner to /output/entry.txt.
"""

import os

# Revised after scoring: a colon gives the spoken pause before the punchline,
# and "has moved in" lands the personification harder than "moved in".
LINE = "My fridge and I have an open relationship: I keep opening it hoping someone new has moved in."


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
