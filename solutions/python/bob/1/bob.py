"""Functions determining what Bob will reply to someone when they say something to him or ask him a question."""


def response(hey_bob: str) -> str:
    """Determine Bob's response when someone talks to him."""
    hey_bob = hey_bob.strip()
    
    if hey_bob.endswith("?"):
        return "Calm down, I know what I'm doing!" if hey_bob.isupper() else "Sure."
    if hey_bob.isupper():
        return "Whoa, chill out!"
    if not hey_bob or hey_bob.isspace():
        return "Fine. Be that way!"
    return "Whatever."