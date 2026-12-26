"""Functions for determining the corresponding numerical value of a given color band duo."""

BAND_COLORS = ['black', 'brown', 'red', 'orange', 'yellow', 'green', 'blue', 'violet', 'grey', 'white']


def value(colors: list[str]) -> int:
    """Return the corresponding two digit number value of a given color duo."""
    return int(str(BAND_COLORS.index(colors[0])) + str(BAND_COLORS.index(colors[1])))
