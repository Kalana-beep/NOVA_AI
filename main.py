import sys
import threading
import traceback
from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import QObject, pyqtSignal

from ui.dashboard import NovaDashboard
from assistant.wake_word import WakeWordDetector
from assistant.speaker import speak
from assistant.commands import process_command
from assistant.listener import listen_for_command

class AssistantCore(QObject):
    command_triggered = pyqtSignal(str)
    status_update = pyqtSignal(str)
    history_update = pyqtSignal(str, str)

    def __init__(self):
        super().__init__()
        self.wake_detector = None
        self.is_active = False
        self.continuous_mode = False
        self.listening_for_command = False

    def start(self):
        try:
            self.wake_detector = WakeWordDetector(on_wake=self.on_wake_word)
            self.wake_detector.start()
            self.status_update.emit("Background listening active. Say 'Hi Nova' or click 'Continuous Mode'")
        except Exception as e:
            print(f"Start error: {e}")
            traceback.print_exc()

    def on_wake_word(self):
        if self.continuous_mode or self.is_active or self.listening_for_command:
            return
        self.is_active = True
        self.status_update.emit("Wake word detected – listening for command...")
        speak("Yes, how can I help you?")
        self._listen_for_user_command(use_wake=True)

    def start_continuous_mode(self):
        if self.continuous_mode:
            self.stop_continuous_mode()
            return
        self.continuous_mode = True
        self.status_update.emit("Continuous mode ON – listening for commands (no wake word needed)")
        speak("Continuous mode activated. You can speak any command now. Say 'stop listening' to exit.")
        self._listen_for_user_command(use_wake=False)

    def stop_continuous_mode(self):
        self.continuous_mode = False
        self.status_update.emit("Continuous mode OFF. Use 'Hi Nova' to wake.")
        speak("Continuous mode deactivated.")

    def _listen_for_user_command(self, use_wake=False):
        if self.listening_for_command:
            return
        self.listening_for_command = True
        threading.Thread(target=self._listen_worker, args=(use_wake,), daemon=True).start()

    def _listen_worker(self, use_wake):
        try:
            command = listen_for_command(timeout=6)
        except Exception as e:
            print(f"Listen error: {e}")
            command = None
        self.listening_for_command = False
        if command:
            self.command_triggered.emit(command)
            if "stop listening" in command.lower():
                if self.continuous_mode:
                    self.stop_continuous_mode()
                else:
                    speak("Stopping active session. Say 'Hi Nova' to wake me.")
                    self.is_active = False
                return
            try:
                response_text = process_command(command, self)
                self.history_update.emit(command, response_text)
            except Exception as e:
                error_msg = f"Error executing command: {str(e)}"
                print(error_msg)
                speak("Sorry, an error occurred while processing the command.")
                self.history_update.emit(command, error_msg)
        else:
            if not self.continuous_mode:
                speak("No command heard, going back to idle.")
                self.is_active = False
            # In continuous mode, just say nothing and listen again
        if self.continuous_mode and not self.listening_for_command:
            # Small delay to avoid CPU spinning
            threading.Timer(0.5, self._listen_for_user_command, args=(False,)).start()

    def execute_confirmed_command(self, command):
        try:
            response = process_command(command, self, confirmed=True)
            self.history_update.emit(command, response)
        except Exception as e:
            self.history_update.emit(command, f"Error: {str(e)}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    core = AssistantCore()
    gui = NovaDashboard(core)
    gui.show()
    core.start()
    sys.exit(app.exec_())