import os
import glob
import random
import pygame

# Initialize pygame mixer once
pygame.mixer.init()

class MusicPlayer:
    def __init__(self, music_folder=None):
        self.music_folder = music_folder or os.path.expanduser("~/Music")
        self.playlist = []
        self.current_index = -1
        self.is_playing = False
        self.current_file = None
        self.scan_music_files()

    def scan_music_files(self):
        supported_formats = ['*.mp3', '*.wav', '*.ogg', '*.m4a', '*.flac']
        music_files = []
        for fmt in supported_formats:
            pattern = os.path.join(self.music_folder, '**', fmt)
            music_files.extend(glob.glob(pattern, recursive=True))
        self.playlist = music_files
        print(f"Found {len(self.playlist)} music files in {self.music_folder}")
        return len(self.playlist)

    def play_by_index(self, index):
        if 0 <= index < len(self.playlist):
            self.current_index = index
            self.current_file = self.playlist[index]
            try:
                pygame.mixer.music.load(self.current_file)
                pygame.mixer.music.play()
                self.is_playing = True
                return True, os.path.basename(self.current_file)
            except Exception as e:
                return False, str(e)
        return False, "Song not found"

    def play_by_name(self, song_name):
        for i, filepath in enumerate(self.playlist):
            filename = os.path.basename(filepath).lower()
            if song_name.lower() in filename:
                return self.play_by_index(i)
        return False, "Song not found"

    def play_first(self):
        if self.playlist:
            return self.play_by_index(0)
        return False, "No songs in playlist"

    def play_random(self):
        if self.playlist:
            idx = random.randint(0, len(self.playlist)-1)
            return self.play_by_index(idx)
        return False, "No songs in playlist"

    def pause(self):
        if self.is_playing:
            pygame.mixer.music.pause()
            self.is_playing = False
            return True
        return False

    def resume(self):
        if not self.is_playing and self.current_file:
            pygame.mixer.music.unpause()
            self.is_playing = True
            return True
        return False

    def stop(self):
        pygame.mixer.music.stop()
        self.is_playing = False
        self.current_file = None
        self.current_index = -1
        return True

    def next(self):
        if self.playlist and self.current_index >= 0:
            nxt = (self.current_index + 1) % len(self.playlist)
            return self.play_by_index(nxt)
        elif self.playlist:
            return self.play_first()
        return False, "No songs in playlist"

    def previous(self):
        if self.playlist and self.current_index > 0:
            prev = self.current_index - 1
            return self.play_by_index(prev)
        elif self.playlist:
            return self.play_first()
        return False, "No songs in playlist"

    def set_volume(self, vol):
        pygame.mixer.music.set_volume(max(0.0, min(1.0, vol)))
        return True

    def get_current_song(self):
        if self.current_file:
            return os.path.basename(self.current_file)
        return None

    def get_playlist_count(self):
        return len(self.playlist)

# Create a global instance for the module
_player = MusicPlayer()

# Expose functions for easy import in commands.py
def get_playlist_count():
    return _player.get_playlist_count()

def play_by_name(song_name):
    return _player.play_by_name(song_name)

def play_random():
    return _player.play_random()

def pause():
    return _player.pause()

def resume():
    return _player.resume()

def stop():
    return _player.stop()

def next():
    return _player.next()

def previous():
    return _player.previous()

def get_current_song():
    return _player.get_current_song()

def play_first():
    return _player.play_first()