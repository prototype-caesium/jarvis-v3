import os

try:
    from groq import Groq
except ImportError:
    Groq = None


MODEL = "llama-3.3-70b-versatile"


def ask_ai(prompt):
    """Send a prompt to the AI and return its response."""

    if Groq is None:
        return "The Groq library is not installed."

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        return "I need a GROQ_API_KEY environment variable to use my AI."

    try:
        client = Groq(api_key=api_key)

        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are JARVIS, a helpful personal AI assistant. "
                        "Be concise, clear, and useful."
                    ),
                },
                {
                    "role": "user",
                    "content": prompt,
                },
            ],
        )

        return response.choices[0].message.content.strip()

    except Exception as error:
        return f"AI error: {error}"


# Compatibility function for main.py
def ask(prompt):
    return ask_ai(prompt)