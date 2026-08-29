import os

# JARVIS configuration

JARVIS_NAME = "JARVIS"
VERSION = "3.0"

# AI
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = "llama-3.3-70b-versatile"

# Browser
DEFAULT_SEARCH_ENGINE = "google"

# Wake word
WAKE_WORD = "jarvis"

# Memory
MEMORY_FILE = "jarvis_memory.json"

# General settings
DEBUG = False