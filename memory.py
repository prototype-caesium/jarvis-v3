import json
import os

MEMORY_FILE = "jarvis_memory.json"


def load_memory():
    if not os.path.exists(MEMORY_FILE):
        return []

    try:
        with open(MEMORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []


def remember(text, response=None):
    memories = load_memory()

    entry = {
        "user": text,
        "jarvis": response or ""
    }

    memories.append(entry)

    # Keep the memory file reasonably small
    memories = memories[-100:]

    try:
        with open(MEMORY_FILE, "w", encoding="utf-8") as file:
            json.dump(memories, file, indent=2, ensure_ascii=False)

        return True
    except OSError:
        return False


def save_memory(text, response=None):
    return remember(text, response)


def store_memory(text, response=None):
    return remember(text, response)


def get_memories():
    return load_memory()


def clear_memory():
    try:
        if os.path.exists(MEMORY_FILE):
            os.remove(MEMORY_FILE)
        return True
    except OSError:
        return False