"""Cat's Out-of-Office: write the cat's one-line auto-reply.

The joke is built from a cat's actual triage system: a pile of unread
email loses to a single patch of sunlight, because only one of them is
warm. The office phrasing ("strict policy") makes the cat sound like it
has genuinely been left in charge of the inbox.
"""

import os
from pathlib import Path

LINE = (
    "Auto-reply: my human is on vacation. I have 47 unread emails, "
    "one sunbeam crossing the rug at 2 p.m., and a strict policy of "
    "handling whichever is warmest first."
)


def output_path() -> Path:
    """Resolve where entry.txt belongs in the grader and locally."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main() -> None:
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
