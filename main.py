"""Write a one-line joke about robots quietly taking over everyday life.

Gate: UTF-8 text of 1 to 240 characters at /output/entry.txt. The judge
compares jokes in pairs and keeps the funnier, more on-subject one.
"""

import os

LINE = (
    "The kettle now preheats before I wake, the vacuum rearranged the "
    "chairs, and this morning I caught myself asking my own kitchen for "
    "permission to make toast — it approved, with conditions."
)


def main():
    assert 1 <= len(LINE) <= 240, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
