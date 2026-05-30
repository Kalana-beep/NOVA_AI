import keyboard
import subprocess
import os
import time

def play_pause():
    """Send play/pause media key."""
    try:
        keyboard.press_and_release('play/pause media')
    except Exception as e:
        print(f"Play/Pause error: {e}")

def next_track():
    """Skip to next track."""
    try:
        keyboard.press_and_release('next track')
    except Exception as e:
        print(f"Next track error: {e}")

def previous_track():
    """Go to previous track."""
    try:
        keyboard.press_and_release('previous track')
    except Exception as e:
        print(f"Previous track error: {e}")

def play_music():
    """
    Smart music playback:
    - If Spotify is running, send play/pause.
    - Else, launch Spotify and wait a few seconds, then play.
    """
    try:
        # Check if Spotify is already running
        import psutil
        spotify_running = any("Spotify.exe" in p.name() for p in psutil.process_iter())
        if spotify_running:
            keyboard.press_and_release('play/pause media')
        else:
            # Launch Spotify
            subprocess.Popen("spotify")
            time.sleep(3)  # Give it time to open
            keyboard.press_and_release('play/pause media')
    except Exception as e:
        print(f"Play music error: {e}")

def open_spotify_playlist(playlist_uri="spotify:playlist:37i9dQZF1DXcBWIGoYBM5M"):
    """Open a specific Spotify playlist (default: Today's Top Hits)."""
    try:
        subprocess.Popen(playlist_uri)
    except Exception as e:
        print(f"Open playlist error: {e}")