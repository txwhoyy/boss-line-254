"""The unsent line: a renamed deck at midnight, slide 9 at nine."""

import os

LINE = (
    "You renamed my deck 'Q3-final-USE-THIS' at 11:48 p.m., presented "
    "slide 9 as your idea at 9:00, then asked why I never speak up in meetings."
)


def main() -> None:
    # The gate allows 1-200 characters; fail loudly here rather than
    # shipping a line the sealed scorer would mark invalid.
    assert 1 <= len(LINE) <= 200, len(LINE)
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        # Local runs may have a read-only root; stdout still carries the
        # exact line so it can be checked character for character.
        pass
    print(LINE)


if __name__ == "__main__":
    main()
