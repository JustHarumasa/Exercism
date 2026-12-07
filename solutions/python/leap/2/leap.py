"""Utilities for determining leap years in the Gregorian calendar."""

def leap_year(year):
    """Determine whether a given year is a leap year."""
    return year % 4 == 0 and not (year % 100 == 0 and not year % 400 == 0)