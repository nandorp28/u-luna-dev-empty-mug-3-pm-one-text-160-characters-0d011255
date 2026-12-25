"""Emit the mug's 3 PM refill text."""

from pathlib import Path

TEXT = (
    "3pm. Empty since 11:12. You wore headphones with nothing playing "
    "so Sam wouldn't talk. He talked to me instead. "
    "Refill me; I know about his boat."
)


def main() -> None:
    # Gate guard: one non-blank line, inside the 160-character cap,
    # and unmistakably the mug asking at 3pm.
    assert 1 <= len(TEXT) <= 160 and TEXT.strip()
    assert "\n" not in TEXT
    for cue in ("3pm", "Empty", "Refill me"):
        assert cue in TEXT, cue
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(TEXT + "\n", encoding="utf-8")
    print(f"{len(TEXT)} chars -> {target}")


if __name__ == "__main__":
    main()
