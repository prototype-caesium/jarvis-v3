WAKE_WORD = "jarvis"


def detect_wake_word(text):
    """Check whether the wake word is present."""

    if not text:
        return False

    return WAKE_WORD in text.lower().strip()


def remove_wake_word(text):
    """Remove 'Jarvis' from a command."""

    if not text:
        return ""

    words = text.strip().split()

    filtered = [
        word for word in words
        if word.lower().strip(".,!?") != WAKE_WORD
    ]

    return " ".join(filtered).strip()


def is_wake_word(text):
    return detect_wake_word(text)