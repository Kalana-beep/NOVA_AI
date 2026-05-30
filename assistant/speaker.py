import pyttsx3
import threading

_engine = None
_lock = threading.Lock()

def get_engine():
    global _engine
    if _engine is None:
        _engine = pyttsx3.init()
        _engine.setProperty('rate', 180)
        _engine.setProperty('volume', 0.9)
    return _engine

def speak(text):
    def _speak():
        with _lock:
            engine = get_engine()
            engine.say(text)
            engine.runAndWait()
    threading.Thread(target=_speak, daemon=True).start()