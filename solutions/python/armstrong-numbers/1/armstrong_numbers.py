"""Functions for determining whether a number is an Armstrong number."""


def is_armstrong_number(number: int) -> bool:
    """Determine whether a given integer is an Armstrong number."""
    digits = str(number)
    power = len(digits)
    return sum(int(meow) ** power for meow in digits) == number
# DISCLAIMER: No cats are harmed during the production process of this code.