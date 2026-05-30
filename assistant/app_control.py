import os
import subprocess
import psutil

# -----------------------------
# Generic Process Killer
# -----------------------------
def close_process(process_name):
    for proc in psutil.process_iter(['pid', 'name']):
        try:
            if proc.info['name'] and process_name.lower() in proc.info['name'].lower():
                proc.kill()
        except:
            pass

# -----------------------------
# Browsers
# -----------------------------
def open_chrome():
    subprocess.Popen("start chrome", shell=True)

def close_chrome():
    close_process("chrome.exe")

def open_edge():
    subprocess.Popen("start msedge", shell=True)

def close_edge():
    close_process("msedge.exe")

# -----------------------------
# VS Code
# -----------------------------
def open_vscode():
    subprocess.Popen(r"C:\Users\USER\AppData\Local\Programs\Microsoft VS Code\Code.exe")

def close_vscode():
    close_process("Code.exe")

# -----------------------------
# MongoDB Compass
# -----------------------------
def open_mongodb_compass():
    subprocess.Popen(r"C:\Users\USER\AppData\Local\MongoDBCompass\MongoDBCompass.exe")

def close_mongodb_compass():
    close_process("MongoDBCompass.exe")

# -----------------------------
# WhatsApp (Fixed)
# -----------------------------
def open_whatsapp():
    subprocess.Popen("start whatsapp:", shell=True)

def close_whatsapp():
    # Try both possible executable names
    close_process("WhatsApp.exe")
    close_process("WhatsAppDesktop.exe")
    # Also try taskkill as fallback
    os.system("taskkill /f /im WhatsApp.exe 2>nul")
    os.system("taskkill /f /im WhatsAppDesktop.exe 2>nul")

# -----------------------------
# Microsoft Teams
# -----------------------------
def open_teams():
    subprocess.Popen("start msteams:", shell=True)

def close_teams():
    close_process("ms-teams.exe")
    os.system("taskkill /f /im Teams.exe 2>nul")

# -----------------------------
# Zoom
# -----------------------------
def open_zoom():
    subprocess.Popen("start zoommtg:", shell=True)

def close_zoom():
    close_process("Zoom.exe")

# -----------------------------
# Calculator
# -----------------------------
def open_calculator():
    subprocess.Popen("calc")

def close_calculator():
    close_process("CalculatorApp.exe")

# -----------------------------
# Notepad
# -----------------------------
def open_notepad():
    subprocess.Popen("notepad")

def close_notepad():
    close_process("notepad.exe")

# -----------------------------
# Paint
# -----------------------------
def open_paint():
    subprocess.Popen("mspaint")

def close_paint():
    close_process("mspaint.exe")

# -----------------------------
# File Explorer
# -----------------------------
def open_file_explorer():
    subprocess.Popen("explorer")

def close_file_explorer():
    close_process("explorer.exe")

# -----------------------------
# Folders
# -----------------------------
def open_downloads():
    os.startfile(os.path.expanduser("~/Downloads"))

def open_documents():
    os.startfile(os.path.expanduser("~/Documents"))

def open_desktop():
    os.startfile(os.path.expanduser("~/Desktop"))

def open_pictures():
    os.startfile(os.path.expanduser("~/Pictures"))

def open_videos():
    os.startfile(os.path.expanduser("~/Videos"))

# -----------------------------
# Microsoft Store
# -----------------------------
def open_store():
    subprocess.Popen("start ms-windows-store:", shell=True)

# -----------------------------
# Spotify & Discord (optional)
# -----------------------------
def open_spotify():
    subprocess.Popen("spotify")

def close_spotify():
    close_process("Spotify.exe")

def open_discord():
    subprocess.Popen("Discord")

def close_discord():
    close_process("Discord.exe")