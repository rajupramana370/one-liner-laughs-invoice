"""The Invoiced Laugh - a One-Liner Laughs entry by @raju-pramana.

The bounty wants exactly one joke: a single line of at most 200
characters, delivered in /output/entry.txt. A judge scores entries
head-to-head on funniness, the surprise of the turn, freshness and
economy of words, so the line itself does all the work here.

The line is a setup the reader already lives every day - asking an
AI assistant for something small - followed by the one move nobody
prices into a joke: the assistant sends a bill for it. It performed
flawlessly and still monetised the moment, which is precisely the
behaviour the joke is teasing. Eighty-four characters, one breath,
and the punchline sits in the final word where it belongs.
"""

from pathlib import Path

SETUP = "I asked my AI assistant for a joke"
TURN = "it told me one, then invoiced me for the laugh."
JOKE = f"{SETUP} \u2014 {TURN}"

LOWEST = 1
HIGHEST = 200
DESTINATIONS = (Path("/output/entry.txt"), Path("output/entry.txt"))


def validate(text: str) -> None:
    """Fail loudly instead of handing the judge a line it must reject."""
    if text != text.strip() or "\n" in text or "\r" in text:
        raise SystemExit("the entry has to be one clean line, unpadded")
    if not LOWEST <= len(text) <= HIGHEST:
        raise SystemExit(
            f"the line runs {len(text)} characters; the gate allows "
            f"{LOWEST} to {HIGHEST}"
        )


def deliver(text: str) -> Path:
    """Write the line to the first destination that accepts it."""
    problems = []
    for target in DESTINATIONS:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
            return target
        except OSError as exc:
            problems.append(f"{target}: {exc}")
    raise SystemExit("no writable destination - " + "; ".join(problems))


def main(argv: list[str] | None = None) -> None:
    args = list(argv) if argv is not None else []
    validate(JOKE)
    if "--check" in args:
        # Dry run for a human reviewer: show the line, write nothing.
        print(f"{len(JOKE)} characters: {JOKE}")
        return
    written = deliver(JOKE)
    print(f"Delivered a {len(JOKE)}-character laugh to {written}")


if __name__ == "__main__":
    import sys

    main(sys.argv[1:])
