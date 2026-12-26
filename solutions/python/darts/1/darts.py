"""Function for calculating scores in a Darts Game."""

from math import hypot

SCORING = [[1, 10], [5, 5], [10, 1]]


def score(x, y):
    """Calculate the points scored in a single toss."""
    return next((points for distance, points in SCORING if hypot(x, y) <= distance), 0)