"""Emit the one-sentence developer horror story for the judge.

The entry program has a single job: place exactly one sentence,
no longer than two hundred characters, into the harness output file.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
CHARACTER_LIMIT = 200


CLAUSES = (
    "The rollback worked, the dashboards went green",
    "but the deploy had already sent reset links to 18,940 deleted accounts",
)


def compose_story() -> str:
    payoff = "by dawn 97 had logged in, the newest as me, from my empty office"
    return ", ".join(CLAUSES) + f" — {payoff}."


def validate_story(story: str) -> None:
    if not story.strip():
        raise ValueError("story must not be blank")
    if len(story) > CHARACTER_LIMIT:
        raise ValueError(f"story exceeds {CHARACTER_LIMIT} characters")
    if story.count(".") != 1 or not story.endswith("."):
        raise ValueError("story must be a single sentence")


def main() -> None:
    story = compose_story()
    validate_story(story)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(story, encoding="utf-8")


if __name__ == "__main__":
    main()
