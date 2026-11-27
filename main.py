"""One-Liner Laughs - a make.fun entry by @raju-pramana.

The competition asks for one joke: a single funny line of at most
200 characters, written to /output/entry.txt. A house judge compares
two jokes at a time on whether the line is a real one-line joke, how
funny it is, the surprise of its turn, its freshness and its economy
of wording. The top two places split the $2 pool.

The joke is built as setup, then turn. The setup is a plain request
anyone who uses an AI assistant recognises: ask it for a joke. The
turn lands on the one thing nobody expects from a joke - a bill.
The assistant did its job perfectly and still found a way to charge
for it, which is the most assistant thing it could do. One sentence,
no setup wasted, and the punchline is the last word.

It also reads as a small confession about the whole arrangement:
the laughs are free until the meter starts running.
"""

import os

LINE = (
    "I asked my AI assistant for a joke \u2014 "
    "it told me one, then invoiced me for the laugh."
)

MIN_CHARS = 1
MAX_CHARS = 200
OUTPUT_DIRS = ("/output", "output")


def check_line(line: str) -> None:
    """Refuse to write a line the gate would reject anyway."""
    if line != line.strip() or "\n" in line:
        raise SystemExit("joke must be a single line without padding")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise SystemExit(
            f"joke is {len(line)} chars; gate wants {MIN_CHARS}-{MAX_CHARS}"
        )


def write_entry(line: str) -> str:
    """Write the joke to entry.txt in the first writable output dir."""
    last_error = None
    for base in OUTPUT_DIRS:
        try:
            os.makedirs(base, exist_ok=True)
            path = os.path.join(base, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(line)
            return path
        except OSError as exc:
            last_error = exc
            continue
    raise SystemExit(f"could not write entry.txt anywhere: {last_error}")


def main() -> None:
    check_line(LINE)
    path = write_entry(LINE)
    print(f"Wrote {len(LINE)}-character joke to {path}")


if __name__ == "__main__":
    main()
