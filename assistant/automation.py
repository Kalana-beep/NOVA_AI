import subprocess
import os
import threading
import pyautogui
import cv2
import numpy as np
from datetime import datetime
from PIL import ImageGrab
import time
import webbrowser

_recording = False
_out = None
_recording_thread = None

def take_screenshot():
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = os.path.expanduser(f"~/Desktop/screenshot_{timestamp}.png")
    pyautogui.screenshot(path)
    return path

def start_recording():
    global _recording, _out, _recording_thread
    if _recording:
        return
    _recording = True
    _recording_thread = threading.Thread(target=_record_screen, daemon=True)
    _recording_thread.start()

def stop_recording():
    global _recording, _out
    _recording = False
    if _out:
        _out.release()

def _record_screen():
    global _out
    fourcc = cv2.VideoWriter_fourcc(*'XVID')
    fps = 10.0
    screen_size = (1920, 1080)  # adjust to your screen
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    out_path = os.path.expanduser(f"~/Desktop/recording_{timestamp}.avi")
    _out = cv2.VideoWriter(out_path, fourcc, fps, screen_size)
    while _recording:
        img = ImageGrab.grab(bbox=(0, 0, screen_size[0], screen_size[1]))
        frame = np.array(img)
        frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
        _out.write(frame)
        time.sleep(1/fps)
    _out.release()
    _out = None

def coding_workspace():
    subprocess.Popen("code")
    subprocess.Popen("cmd")
    webbrowser.open("https://github.com")

def daily_productivity():
    webbrowser.open("https://calendar.google.com")
    webbrowser.open("https://mail.google.com")
    subprocess.Popen("notepad")