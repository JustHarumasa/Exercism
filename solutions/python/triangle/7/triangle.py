"""Functions to determine the type of a triangle from its sides."""

def triangle_validity(sides: list[int | float]) -> bool:
    """Verify the sides make up a valid triangle."""
    short, middle, long = sorted(sides)
    return short > 0 and short + middle >= long


def equilateral(sides: list[int | float]) -> bool:
    """Determine whether the triangle is equilateral."""
    return triangle_validity(sides) and len(set(sides)) == 1


def isosceles(sides: list[int | float]) -> bool:
    """Determine whether the triangle is isosceles."""
    return triangle_validity(sides) and len(set(sides)) <= 2


def scalene(sides: list[int | float]) -> bool:
    """Determine whether the triangle is scalene."""
    return triangle_validity(sides) and len(set(sides)) == 3