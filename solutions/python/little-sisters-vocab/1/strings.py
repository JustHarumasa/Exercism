"""Functions for creating, transforming, and adding prefixes to strings."""


def add_prefix_un(word: str) -> str:
    """Take the given word and add the 'un' prefix."""
    return "un" + word


def make_word_groups(vocab_words: list[str]) -> str:
    """Transform a list containing a prefix and words."""
    separator = " :: " + vocab_words[0]
    return separator.join(vocab_words)


def remove_suffix_ness(word: str) -> str:
    """Remove the suffix from the word while keeping spelling in mind."""
    word = word[:-4]
    if word[-1] == "i":
        word = word[:-1] + "y"
    return word
    

def adjective_to_verb(sentence: str, index: int) -> str:
    """Change the adjective within the sentence to a verb."""
    if index == -1:
        sentence = sentence[:-1]
    return sentence.split()[index] + "en"
