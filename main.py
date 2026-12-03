"""One-star review of Earth from a disappointed alien tourist."""

import os

REVIEW = (
    "My guide let his small tame wolf choose our dawn route, then handed me "
    "its droppings in a warm bag to carry home like a souvenir. "
    "One star: on Earth, the pet employs the staff."
)


def main() -> None:
    assert 1 <= len(REVIEW) <= 250
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(REVIEW)


if __name__ == "__main__":
    main()
