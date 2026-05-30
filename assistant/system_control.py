import os
import subprocess
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
import screen_brightness_control as sbc

# -----------------------------
# Volume Control
# -----------------------------
def get_volume_interface():
    devices = AudioUtilities.GetSpeakers()
    interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
    return cast(interface, POINTER(IAudioEndpointVolume))

def volume_up():
    try:
        volume = get_volume_interface()
        current = volume.GetMasterVolumeLevelScalar()
        new_vol = min(current + 0.1, 1.0)
        volume.SetMasterVolumeLevelScalar(new_vol, None)
    except Exception as e:
        print(f"Volume up error: {e}")

def volume_down():
    try:
        volume = get_volume_interface()
        current = volume.GetMasterVolumeLevelScalar()
        new_vol = max(current - 0.1, 0.0)
        volume.SetMasterVolumeLevelScalar(new_vol, None)
    except Exception as e:
        print(f"Volume down error: {e}")

def mute_volume():
    try:
        volume = get_volume_interface()
        volume.SetMute(1, None)
    except Exception as e:
        print(f"Mute error: {e}")

def unmute_volume():
    try:
        volume = get_volume_interface()
        volume.SetMute(0, None)
    except Exception as e:
        print(f"Unmute error: {e}")

# -----------------------------
# Brightness Control
# -----------------------------
def brightness_up():
    try:
        current = sbc.get_brightness()[0]
        sbc.set_brightness(min(current + 10, 100))
    except Exception as e:
        print(f"Brightness up error: {e}")

def brightness_down():
    try:
        current = sbc.get_brightness()[0]
        sbc.set_brightness(max(current - 10, 0))
    except Exception as e:
        print(f"Brightness down error: {e}")

# -----------------------------
# System Power & Network
# -----------------------------
def shutdown():
    os.system("shutdown /s /t 1")

def restart():
    os.system("shutdown /r /t 1")

def sleep():
    os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")

def lock_screen():
    os.system("rundll32.exe user32.dll,LockWorkStation")

def wifi_on():
    subprocess.run("netsh interface set interface \"Wi-Fi\" admin=enabled", shell=True)

def wifi_off():
    subprocess.run("netsh interface set interface \"Wi-Fi\" admin=disabled", shell=True)

def bluetooth_on():
    subprocess.run("powershell -Command \"(Get-PnpDevice -Class Bluetooth -FriendlyName *'Radio'* | Enable-PnpDevice)\"", shell=True)

def bluetooth_off():
    subprocess.run("powershell -Command \"(Get-PnpDevice -Class Bluetooth -FriendlyName *'Radio'* | Disable-PnpDevice)\"", shell=True)