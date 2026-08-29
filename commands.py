import os
import subprocess
import shutil


def open_app(app_name):
    """Open common Linux/Chromebook applications."""

    apps = {
        "chrome": ["google-chrome"],
        "browser": ["google-chrome"],
        "calculator": ["gnome-calculator"],
        "calculator app": ["gnome-calculator"],
        "files": ["thunar"],
        "file manager": ["thunar"],
        "terminal": ["x-terminal-emulator"],
        "text editor": ["mousepad"],
    }

    command = apps.get(app_name.lower())

    if not command:
        return False

    try:
        subprocess.Popen(
            command,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        return True
    except Exception:
        return False


def handle_command(text):
    """Handle basic Jarvis laptop commands."""

    command = text.lower().strip()

    # Open applications
    if command.startswith("open "):
        app = command[5:].strip()

        if open_app(app):
            print(f"JARVIS: Opening {app}.")
            return True

    # Show current directory
    if command in ["show files", "list files"]:
        try:
            files = os.listdir(".")
            print("JARVIS:")
            for file in files:
                print(f"  {file}")
            return True
        except Exception:
            return False

    # Open home folder
    if command in ["open home", "open home folder"]:
        try:
            subprocess.Popen(["xdg-open", os.path.expanduser("~")])
            return True
        except Exception:
            return False

    # Open downloads
    if command in ["open downloads", "open downloads folder"]:
        try:
            downloads = os.path.expanduser("~/Downloads")
            os.makedirs(downloads, exist_ok=True)
            subprocess.Popen(["xdg-open", downloads])
            return True
        except Exception:
            return False

    # Open project folder
    if command in ["open jarvis", "open jarvis project"]:
        try:
            project = os.path.expanduser("~/jarvis-v3")
            subprocess.Popen(["xdg-open", project])
            return True
        except Exception:
            return False

    return False


# Compatibility aliases
def execute_command(text):
    return handle_command(text)


def run_command(text):
    return handle_command(text)