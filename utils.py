import datetime
import os
import platform


def get_time():
    return datetime.datetime.now().strftime("%I:%M %p")


def get_date():
    return datetime.datetime.now().strftime("%A, %d %B %Y")


def get_system_info():
    return {
        "system": platform.system(),
        "release": platform.release(),
        "machine": platform.machine(),
        "processor": platform.processor(),
    }


def open_path(path):
    """Open a file or folder using the system default application."""

    if not os.path.exists(path):
        return False

    try:
        os.system(f'xdg-open "{path}"')
        return True
    except Exception:
        return False


def clean_text(text):
    if not text:
        return ""

    return " ".join(text.strip().split())