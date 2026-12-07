"""Functions to calculate the number of grains of wheat on a chessboard."""

def square(number: int) -> int:
    """Calculate the number of grains on a given square."""
    if not 1 <= number <= 64:
        raise ValueError("square must be between 1 and 64")
    return 2 ** (number - 1)


def total() -> int:
    """Calculate the total number of grains in all 64 squares."""
    return 2 ** 64 - 1
