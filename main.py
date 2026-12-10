"""Letter to Your Future Self: One Crypto Lesson.

Writes a short letter to the writer's future self about one crypto
lesson worth remembering, to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python standard library only.
"""

import os

ENTRY = (
    "Dear future me, remember the night you panic-sold at the bottom because "
    "the chart screamed louder than your plan. It cost a month's rent "
    "and a year of sleep you never got back. Next time, write the plan down before you buy, "
    "walk away when your hands shake, and let me \u2014 you, later \u2014 "
    "keep the coins."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
