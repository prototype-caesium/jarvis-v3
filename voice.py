import speech_recognition as sr


recognizer = sr.Recognizer()


def listen():
    """Listen to the microphone and return recognized text."""

    try:
        with sr.Microphone() as source:
            print("JARVIS: Listening...")
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=10
            )

        print("JARVIS: Processing...")

        text = recognizer.recognize_google(audio)

        return text.strip()

    except sr.WaitTimeoutError:
        return None

    except sr.UnknownValueError:
        print("JARVIS: I couldn't understand that.")
        return None

    except sr.RequestError as error:
        print(f"JARVIS: Speech service unavailable: {error}")
        return None

    except Exception as error:
        print(f"JARVIS: Microphone error: {error}")
        return None


def listen_command():
    return listen()


def get_command():
    return listen()


def recognize_speech():
    return listen()


def speech_to_text():
    return listen()