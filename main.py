#!/usr/bin/env python3
"""make.fun bounty entry: One Star, Five Stars for the Food.

One dish, two reviews: a one-star rant and a five-star rave,
both about the exact same plate.
"""

LINE = (
    "One star: the soup was cold, the waiter vanished, the bread was a rumor. "
    "Five stars: the soup was cold, the waiter vanished, the bread was a rumor "
    "— and I have never felt more alive. Same table, same night, same soup."
)


def review():
    """Return the one-line food review."""
    return LINE


def main():
    print(review())


if __name__ == "__main__":
    main()
