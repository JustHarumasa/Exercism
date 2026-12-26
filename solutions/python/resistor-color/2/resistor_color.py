"""Functions for organizing the color bands and their respective numerical values."""

BAND_COLORS: list[str] = ['black', 'brown', 'red', 'orange', 'yellow', 'green', 'blue', 'violet', 'grey', 'white']


def color_code(color: str) -> int:
    """Return the corresponding numerical value of a given color band."""
    return BAND_COLORS.index(color)


def colors() -> list[str]:
    """List the different band colors."""
    return BAND_COLORS
