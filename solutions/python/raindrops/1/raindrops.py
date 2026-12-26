"""Function for determining a given number's raindrop sounds based on its divisibility by different integers."""


def convert(number: int) -> str:
    """Convert a number into its corresponding raindrop sounds."""
    sound = ''
    if number % 3 == 0:
        sound += 'Pling'
    if number % 5 == 0:
        sound += 'Plang'
    if number % 7 == 0:
        sound += 'Plong'
    return sound or str(number)
