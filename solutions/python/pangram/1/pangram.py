"""Function for checking the validity of a sentence suggestion submission for the competition."""


def is_pangram(sentence: str) -> bool:
    """Determine if a given sentence is a pangram."""
    return all(letter in sentence.lower() for letter in 'abcdefghijklmnopqrstuvwxyz')