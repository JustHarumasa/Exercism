"""Functions for organizing the color bands and their respective numerical values."""


def color_code(color: str) -> int:
    """Return the corresponding numerical value of a given color band."""
    return colors().index(color)


def colors() -> list[str]:
    """List the different band colors."""
    return ['black', 'brown', 'red', 'orange', 'yellow', 'green', 'blue', 'violet', 'grey', 'white']
