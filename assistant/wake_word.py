import threading
import speech_recognition as sr
import time

class WakeWordDetector(threading.Thread):
    def __init__(self, on_wake):
        super().__init__(daemon=True)
        self.on_wake = on_wake
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.running = True
        self.listening_enabled = True

        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=1)

    def enable_listening(self, enabled):
        self.listening_enabled = enabled

    def run(self):
        while self.running:
            if not self.listening_enabled:
                time.sleep(0.3)
                continue
            try:
                with self.microphone as source:
                    audio = self.recognizer.listen(source, timeout=1, phrase_time_limit=3)
                text = self.recognizer.recognize_google(audio).lower()
                if "hi nova" in text or "high nova" in text:
                    print("Wake word detected!")
                    self.on_wake()
                    self.listening_enabled = False
                    threading.Timer(4.0, lambda: setattr(self, 'listening_enabled', True)).start()
            except sr.WaitTimeoutError:
                continue
            except sr.UnknownValueError:
                continue
            except sr.RequestError:
                continue
            except Exception as e:
                print(f"Wake word error: {e}")

    def stop(self):
        self.running = False