"""
JARVIS V3 - Main Controller
Laptop-only AI assistant for ChromeOS Linux.

Modules:
    voice.py       -> voice input
    ai.py          -> AI responses
    commands.py    -> laptop/system commands
    browser.py     -> browser and web commands
    memory.py      -> memory
    wakeword.py    -> optional wake-word support
"""

import sys
import traceback

print("================================")
print("       JARVIS V3 ONLINE")
print("================================")


# ---------------------------------------------------------
# Load modules
# ---------------------------------------------------------

try:
    import ai
except Exception as e:
    ai = None
    print(f"[AI] Module unavailable: {e}")

try:
    import voice
except Exception as e:
    voice = None
    print(f"[VOICE] Module unavailable: {e}")

try:
    import commands
except Exception as e:
    commands = None
    print(f"[COMMANDS] Module unavailable: {e}")

try:
    import browser
except Exception as e:
    browser = None
    print(f"[BROWSER] Module unavailable: {e}")

try:
    import memory
except Exception as e:
    memory = None
    print(f"[MEMORY] Module unavailable: {e}")


# ---------------------------------------------------------
# Text input fallback
# ---------------------------------------------------------

def text_input():
    """Get a command from the keyboard."""
    try:
        return input("\nYou: ").strip()
    except (KeyboardInterrupt, EOFError):
        print("\nJARVIS: Goodbye.")
        sys.exit(0)


# ---------------------------------------------------------
# Voice input
# ---------------------------------------------------------

def get_voice_command():
    """Try to obtain a command from the voice module."""

    if voice is None:
        return None

    functions = [
        "listen",
        "listen_command",
        "get_command",
        "recognize_speech",
        "speech_to_text",
    ]

    for function_name in functions:
        function = getattr(voice, function_name, None)

        if callable(function):
            try:
                result = function()

                if result:
                    return str(result).strip()

            except Exception as e:
                print(f"[VOICE ERROR] {e}")
                return None

    return None


# ---------------------------------------------------------
# AI response
# ---------------------------------------------------------

def ask_ai(user_text):
    """Send a question to the AI module."""

    if ai is None:
        return None

    functions = [
        "ask",
        "ask_ai",
        "chat",
        "get_response",
        "generate_response",
        "process",
    ]

    for function_name in functions:
        function = getattr(ai, function_name, None)

        if callable(function):
            try:
                response = function(user_text)

                if response:
                    return str(response).strip()

            except Exception as e:
                print(f"[AI ERROR] {e}")
                return None

    return None


# ---------------------------------------------------------
# Laptop command execution
# ---------------------------------------------------------

def execute_command(user_text):
    """Try to execute a laptop command."""

    if commands is None:
        return False

    functions = [
        "handle_command",
        "execute_command",
        "run_command",
        "process_command",
        "handle",
        "execute",
    ]

    for function_name in functions:
        function = getattr(commands, function_name, None)

        if callable(function):
            try:
                result = function(user_text)

                # A command handler may return True/False,
                # a response string, or None.
                if result is True:
                    return True

                if isinstance(result, str) and result.strip():
                    print(f"JARVIS: {result}")
                    return True

            except Exception as e:
                print(f"[COMMAND ERROR] {e}")
                return False

    return False


# ---------------------------------------------------------
# Browser commands
# ---------------------------------------------------------

def execute_browser(user_text):
    """Try to handle browser/web commands."""

    if browser is None:
        return False

    functions = [
        "handle_command",
        "execute_command",
        "search",
        "youtube_search",
        "open_url",
    ]

    for function_name in functions:
        function = getattr(browser, function_name, None)

        if callable(function):
            try:
                result = function(user_text)

                if result is True:
                    return True

                if isinstance(result, str) and result.strip():
                    print(f"JARVIS: {result}")
                    return True

            except Exception as e:
                print(f"[BROWSER ERROR] {e}")
                return False

    return False


# ---------------------------------------------------------
# Memory
# ---------------------------------------------------------

def save_memory(user_text, response=None):
    """Save useful conversation information if supported."""

    if memory is None:
        return

    functions = [
        "remember",
        "save_memory",
        "store_memory",
        "add_memory",
    ]

    for function_name in functions:
        function = getattr(memory, function_name, None)

        if callable(function):
            try:
                if response is not None:
                    function(user_text, response)
                else:
                    function(user_text)
                return
            except TypeError:
                try:
                    function(user_text)
                    return
                except Exception:
                    return
            except Exception:
                return


# ---------------------------------------------------------
# Built-in commands
# ---------------------------------------------------------

def built_in_command(user_text):
    """Handle commands directly inside main.py."""

    command = user_text.lower().strip()

    if command in {
        "exit",
        "quit",
        "goodbye",
        "shutdown jarvis",
        "stop jarvis",
    }:
        print("JARVIS: Goodbye.")
        sys.exit(0)

    if command in {
        "hello",
        "hi jarvis",
        "hello jarvis",
    }:
        print("JARVIS: Hello. How can I help?")
        return True

    if command in {
        "who are you",
        "what are you",
    }:
        print("JARVIS: I am your personal AI assistant.")
        return True

    return False


# ---------------------------------------------------------
# Process one command
# ---------------------------------------------------------

def process_command(user_text):
    """Process a single user command."""

    if not user_text:
        return

    print(f"\nYou: {user_text}")

    # Built-in commands
    if built_in_command(user_text):
        return

    # Laptop commands
    if execute_command(user_text):
        return

    # Browser / YouTube / web commands
    if execute_browser(user_text):
        return

    # AI
    response = ask_ai(user_text)

    if response:
        print(f"JARVIS: {response}")
        save_memory(user_text, response)
        return

    # Fallback
    print("JARVIS: I couldn't process that command yet.")


# ---------------------------------------------------------
# Main loop
# ---------------------------------------------------------

def main():

    print("Laptop controls: READY" if commands else "Laptop controls: OFF")
    print("Browser controls: READY" if browser else "Browser controls: OFF")
    print("AI: READY" if ai else "AI: OFF")

    print("\nSay/type a command.")
    print("Type 'exit' to close Jarvis.\n")

    while True:

        # Try voice first
        command = get_voice_command()

        # If voice isn't available, use keyboard
        if not command:
            command = text_input()

        process_command(command)


# ---------------------------------------------------------
# Start Jarvis
# ---------------------------------------------------------

if __name__ == "__main__":
    try:
        main()

    except KeyboardInterrupt:
        print("\n\nJARVIS: Shutdown requested.")
        sys.exit(0)

    except Exception:
        print("\n[JARVIS CRITICAL ERROR]")
        traceback.print_exc()
        sys.exit(1)
