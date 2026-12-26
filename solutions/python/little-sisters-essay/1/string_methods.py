"""Functions to help edit essay homework using string manipulation."""


def capitalize_title(title: str) -> str:
    """Convert the first letter of each word in the title to uppercase if needed."""
    return title.title()


def check_sentence_ending(sentence: str) -> bool:
    """Check the ending of the sentence to verify that a period is present."""
    return sentence.endswith('.')


def clean_up_spacing(sentence: str) -> str:
    """Trim any leading or trailing whitespace from the sentence."""
    return sentence.strip()


def replace_word_choice(sentence: str, old_word: str, new_word: str) -> str:
    """Replace a word in the provided sentence with a new one."""
    return sentence.replace(old_word, new_word)
