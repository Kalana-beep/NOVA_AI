import speech_recognition as sr

recognizer = sr.Recognizer()
microphone = sr.Microphone()

with microphone as source:
    recognizer.adjust_for_ambient_noise(source, duration=1)

def listen_for_command(timeout=5):
    try:
        with microphone as source:
            print("Listening for command...")
            audio = recognizer.listen(source, timeout=timeout, phrase_time_limit=8)
        text = recognizer.recognize_google(audio).lower()
        print(f"Command recognized: {text}")
        return text
    except sr.WaitTimeoutError:
        print("No command heard.")
        return None
    except sr.UnknownValueError:
        print("Could not understand command.")
        return None
    except sr.RequestError as e:
        print(f"Speech recognition service error: {e}")
        return None