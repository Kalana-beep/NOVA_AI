import sys
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
import psutil

class NovaDashboard(QMainWindow):
    def __init__(self, core):
        super().__init__()
        self.core = core
        self.setWindowTitle("Nova AI – Hands‑Free Voice Assistant")
        self.setGeometry(100, 100, 950, 650)
        self.setStyleSheet(self.get_stylesheet())
        self.setup_ui()
        self.connect_signals()
        self.start_system_monitor()

    def get_stylesheet(self):
        return """
            QMainWindow {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                            stop:0 #1a1a2e, stop:1 #16213e);
            }
            QLabel {
                color: #e0e0e0;
                font-family: 'Segoe UI', 'Arial';
                background: transparent;
            }
            QTextEdit {
                background-color: #0f3460;
                color: #e94560;
                border: 2px solid #e94560;
                border-radius: 15px;
                padding: 10px;
                font-family: 'Consolas', monospace;
                font-size: 13px;
            }
            QPushButton {
                background-color: #e94560;
                color: white;
                border-radius: 25px;
                padding: 8px 20px;
                font-weight: bold;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #ff6b8b;
            }
            #status_label {
                font-size: 16px;
                font-weight: bold;
                color: #00adb5;
                background-color: rgba(0,0,0,0.5);
                border-radius: 20px;
                padding: 8px;
            }
            #title_label {
                font-size: 28px;
                font-weight: bold;
                color: #eeeeee;
                background: none;
            }
            #sys_info {
                font-size: 14px;
                background-color: #222831;
                border-radius: 15px;
                padding: 8px;
            }
        """

    def setup_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)
        layout.setSpacing(15)

        title = QLabel("🎤 NOVA AI • ALWAYS LISTENING")
        title.setObjectName("title_label")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        self.wake_label = QLabel("🔊 Wake word: 'Hi Nova'")
        self.wake_label.setAlignment(Qt.AlignCenter)
        self.wake_label.setStyleSheet("font-size: 18px; background: rgba(0,0,0,0.4); border-radius: 20px; padding: 5px;")
        layout.addWidget(self.wake_label)

        self.continuous_btn = QPushButton("🔁 Start Continuous Mode (Always Listen)")
        self.continuous_btn.clicked.connect(self.toggle_continuous_mode)
        layout.addWidget(self.continuous_btn)

        self.status_label = QLabel("🌟 Idle – waiting for 'Hi Nova' or click button")
        self.status_label.setObjectName("status_label")
        self.status_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.status_label)

        history_title = QLabel("📜 Voice Command History")
        history_title.setStyleSheet("font-size: 18px; font-weight: bold; background: none;")
        layout.addWidget(history_title)
        self.history_area = QTextEdit()
        self.history_area.setReadOnly(True)
        layout.addWidget(self.history_area)

        self.sys_info = QLabel("CPU: --% | RAM: --%")
        self.sys_info.setObjectName("sys_info")
        self.sys_info.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.sys_info)

        footer = QLabel("✨ Hands‑free only – say 'Hi Nova' OR click Continuous Mode")
        footer.setAlignment(Qt.AlignCenter)
        footer.setStyleSheet("font-size: 12px; background: none; color: #aaa;")
        layout.addWidget(footer)

    def connect_signals(self):
        self.core.status_update.connect(self.update_status)
        self.core.history_update.connect(self.add_history)

    def toggle_continuous_mode(self):
        self.core.start_continuous_mode()
        if self.core.continuous_mode:
            self.continuous_btn.setText("⏹️ Stop Continuous Mode")
            self.continuous_btn.setStyleSheet("background-color: #f39c12;")
        else:
            self.continuous_btn.setText("🔁 Start Continuous Mode (Always Listen)")
            self.continuous_btn.setStyleSheet("")

    def update_status(self, msg):
        self.status_label.setText(f"🎙️ {msg}")
        if "continuous mode ON" in msg.lower():
            self.status_label.setStyleSheet("background-color: #27ae60; color: white; border-radius: 20px; padding: 8px;")
            QTimer.singleShot(3000, lambda: self.status_label.setStyleSheet(""))
        elif "continuous mode OFF" in msg.lower():
            self.status_label.setStyleSheet("background-color: #e94560; color: white; border-radius: 20px; padding: 8px;")
            QTimer.singleShot(3000, lambda: self.status_label.setStyleSheet(""))
        else:
            self.status_label.setStyleSheet("")

    def add_history(self, user_cmd, assistant_resp):
        timestamp = QDateTime.currentDateTime().toString("hh:mm:ss")
        self.history_area.append(f"[{timestamp}] 👤 You: {user_cmd}")
        self.history_area.append(f"[{timestamp}] 🤖 Nova: {assistant_resp}\n")
        scrollbar = self.history_area.verticalScrollBar()
        scrollbar.setValue(scrollbar.maximum())

    def start_system_monitor(self):
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_system_stats)
        self.timer.start(2000)

    def update_system_stats(self):
        cpu = psutil.cpu_percent()
        mem = psutil.virtual_memory().percent
        self.sys_info.setText(f"💻 CPU: {cpu}% | 🧠 RAM: {mem}%")