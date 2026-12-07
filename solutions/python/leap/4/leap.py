"""Utilities for determining leap years in the Gregorian calendar."""

def leap_year(year: int) -> bool:
    """Determine whether a given year is a leap year."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)