"""Functions to determine the type of a triangle from its sides."""

def equilateral(sides: list[int | float]) -> bool:
    """Determine whether the triangle is equilateral."""
    a, b, c = sorted(sides)
    return a > 0 and a == c


def isosceles(sides: list[int | float]) -> bool:
    """Determine whether the triangle is isosceles."""
    a, b, c = sorted(sides)
    return a > 0 and a + b >= c and (a == b or b == c)


def scalene(sides: list[int | float]) -> bool:
    """Determine whether the triangle is scalene."""
    a, b, c = sorted(sides)
    return a > 0 and a + b >= c and a < b < c