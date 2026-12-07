"""Functions to determine the type of a triangle from its sides."""

def equilateral(sides: list[int | float]) -> bool:
    """Determine whether the triangle is equilateral."""
    short, _middle, long = sorted(sides)
    return short > 0 and short == long


def isosceles(sides: list[int | float]) -> bool:
    """Determine whether the triangle is isosceles."""
    short, middle, long = sorted(sides)
    return short > 0 and short + middle >= long and middle in (short, long)


def scalene(sides: list[int | float]) -> bool:
    """Determine whether the triangle is scalene."""
    short, middle, long = sorted(sides)
    return short + middle >= long and 0 < short < middle < long