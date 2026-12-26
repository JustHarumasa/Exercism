"""Functions for calculating the number of steps taken for a positive integer to reach 1 according to the rules of the Collatz Conjecture."""


def steps(number: int) -> int:
    """Calculate the number of steps a number takes to reach 1 according to the rules of the Collatz Conjecture."""
    if number <= 0:
        raise ValueError("Only positive integers are allowed")

    step = 0
    while number != 1:
        if number % 2 == 0:
            number //= 2
        else:
            number = number * 3 + 1
        step += 1
    return step