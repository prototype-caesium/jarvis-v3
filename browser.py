import webbrowser
from urllib.parse import quote


def open_url(url):
    """Open a URL in the default browser."""
    try:
        webbrowser.open(url)
        return True
    except Exception:
        return False


def search_google(query):
    """Search Google."""
    if not query:
        return False

    url = "https://www.google.com/search?q=" + quote(query)
    return open_url(url)


def search_youtube(query):
    """Search YouTube."""
    if not query:
        return False

    url = "https://www.youtube.com/results?search_query=" + quote(query)
    return open_url(url)


def handle_command(text):
    """Handle browser and YouTube commands."""

    command = text.strip()
    lower = command.lower()

    # YouTube search
    if lower.startswith("search youtube for "):
        query = command[len("search youtube for "):].strip()
        return search_youtube(query)

    if lower.startswith("youtube search "):
        query = command[len("youtube search "):].strip()
        return search_youtube(query)

    # Google search
    if lower.startswith("search google for "):
        query = command[len("search google for "):].strip()
        return search_google(query)

    if lower.startswith("google search "):
        query = command[len("google search "):].strip()
        return search_google(query)

    # General web search
    if lower.startswith("search for "):
        query = command[len("search for "):].strip()
        return search_google(query)

    # Open websites
    if lower in ["open google", "open google.com"]:
        return open_url("https://www.google.com")

    if lower in ["open youtube", "open youtube.com"]:
        return open_url("https://www.youtube.com")

    if lower in ["open github", "open github.com"]:
        return open_url("https://github.com")

    return False


# Compatibility aliases
def execute_command(text):
    return handle_command(text)


def search(query):
    return search_google(query)