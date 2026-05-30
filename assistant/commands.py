import webbrowser
import os
import re
import pywhatkit as kit
from assistant.speaker import speak
from assistant import app_control, system_control, ai_chat, automation, media_control, memory
import assistant.music_player as music_player   # <-- corrected import

def confirm_dangerous_action(command, core):
    from assistant.listener import listen_for_command
    speak("Are you sure? Please say yes or no.")
    answer = listen_for_command(timeout=5)
    if answer and "yes" in answer:
        core.execute_confirmed_command(command)
        return True
    else:
        speak("Action cancelled.")
        return False

def process_command(command, core, confirmed=False):
    if not command or not isinstance(command, str):
        return "No command received."

    cmd = command.lower().strip()

    if "stop listening" in cmd:
        return "Assistant deactivated until next wake word or button press."

    try:
        # ---------- Application Control ----------
        if "open chrome" in cmd:
            app_control.open_chrome()
            return "Opening Chrome"
        elif "close chrome" in cmd:
            app_control.close_chrome()
            return "Chrome closed"
        elif "open edge" in cmd:
            app_control.open_edge()
            return "Opening Edge"
        elif "close edge" in cmd:
            app_control.close_edge()
            return "Edge closed"
        elif "open vs code" in cmd or "open visual studio code" in cmd:
            app_control.open_vscode()
            return "Opening VS Code"
        elif "close vs code" in cmd:
            app_control.close_vscode()
            return "VS Code closed"
        elif "open mongodb compass" in cmd:
            app_control.open_mongodb_compass()
            return "Opening MongoDB Compass"
        elif "close mongodb compass" in cmd:
            app_control.close_mongodb_compass()
            return "MongoDB Compass closed"
        elif "open whatsapp" in cmd:
            app_control.open_whatsapp()
            return "Opening WhatsApp"
        elif "close whatsapp" in cmd:
            app_control.close_whatsapp()
            return "WhatsApp closed"
        elif "open teams" in cmd:
            app_control.open_teams()
            return "Opening Teams"
        elif "close teams" in cmd:
            app_control.close_teams()
            return "Teams closed"
        elif "open zoom" in cmd:
            app_control.open_zoom()
            return "Opening Zoom"
        elif "close zoom" in cmd:
            app_control.close_zoom()
            return "Zoom closed"
        elif "open calculator" in cmd:
            app_control.open_calculator()
            return "Opening Calculator"
        elif "close calculator" in cmd:
            app_control.close_calculator()
            return "Calculator closed"
        elif "open notepad" in cmd:
            app_control.open_notepad()
            return "Opening Notepad"
        elif "close notepad" in cmd:
            app_control.close_notepad()
            return "Notepad closed"
        elif "open paint" in cmd:
            app_control.open_paint()
            return "Opening Paint"
        elif "close paint" in cmd:
            app_control.close_paint()
            return "Paint closed"
        elif "open file explorer" in cmd:
            app_control.open_file_explorer()
            return "Opening File Explorer"
        elif "close file explorer" in cmd:
            app_control.close_file_explorer()
            return "File Explorer closed"
        elif "open download" in cmd or "open downloads" in cmd:
            app_control.open_downloads()
            return "Opening Downloads folder"
        elif "open document" in cmd or "open documents" in cmd:
            app_control.open_documents()
            return "Opening Documents folder"
        elif "open desktop" in cmd:
            app_control.open_desktop()
            return "Opening Desktop folder"
        elif "open picture" in cmd or "open pictures" in cmd:
            app_control.open_pictures()
            return "Opening Pictures folder"
        elif "open video" in cmd or "open videos" in cmd:
            app_control.open_videos()
            return "Opening Videos folder"
        elif "open microsoft store" in cmd:
            app_control.open_store()
            return "Opening Microsoft Store"
        elif "open spotify" in cmd:
            app_control.open_spotify()
            return "Opening Spotify"
        elif "close spotify" in cmd:
            app_control.close_spotify()
            return "Spotify closed"
        elif "open discord" in cmd:
            app_control.open_discord()
            return "Opening Discord"
        elif "close discord" in cmd:
            app_control.close_discord()
            return "Discord closed"

        # ---------- Website Control ----------
        elif "open youtube" in cmd:
            webbrowser.open("https://youtube.com")
            return "Opening YouTube"
        elif "open google" in cmd:
            webbrowser.open("https://google.com")
            return "Opening Google"
        elif "open github" in cmd:
            webbrowser.open("https://github.com")
            return "Opening GitHub"
        elif "search on youtube" in cmd:
            query = cmd.replace("search on youtube", "").strip()
            kit.playonyt(query)
            return f"Searching YouTube for {query}"
        elif "search google" in cmd:
            query = cmd.replace("search google", "").strip()
            webbrowser.open(f"https://www.google.com/search?q={query}")
            return f"Searching Google for {query}"

        # ---------- System Control ----------
        elif any(phrase in cmd for phrase in ["volume up", "increase volume", "turn up volume"]):
            system_control.volume_up()
            return "Volume increased"
        elif any(phrase in cmd for phrase in ["volume down", "decrease volume", "turn down volume"]):
            system_control.volume_down()
            return "Volume decreased"
        elif any(phrase in cmd for phrase in ["mute volume", "mute", "turn off sound"]):
            system_control.mute_volume()
            return "Volume muted"
        elif any(phrase in cmd for phrase in ["brightness up", "increase brightness", "make brighter"]):
            system_control.brightness_up()
            return "Brightness increased"
        elif any(phrase in cmd for phrase in ["brightness down", "decrease brightness", "make dimmer"]):
            system_control.brightness_down()
            return "Brightness decreased"
        elif "shutdown" in cmd:
            if not confirmed:
                return confirm_dangerous_action(command, core)
            system_control.shutdown()
            return "Shutting down..."
        elif "restart" in cmd:
            if not confirmed:
                return confirm_dangerous_action(command, core)
            system_control.restart()
            return "Restarting..."
        elif "sleep" in cmd:
            system_control.sleep()
            return "Going to sleep"
        elif "lock screen" in cmd:
            system_control.lock_screen()
            return "Screen locked"
        elif "turn wifi on" in cmd:
            system_control.wifi_on()
            return "WiFi turned on"
        elif "turn wifi off" in cmd:
            system_control.wifi_off()
            return "WiFi turned off"
        elif "turn bluetooth on" in cmd:
            system_control.bluetooth_on()
            return "Bluetooth turned on"
        elif "turn bluetooth off" in cmd:
            system_control.bluetooth_off()
            return "Bluetooth turned off"

        # ---------- Local Music Playback (Fixed) ----------
        elif any(phrase in cmd for phrase in ["play music", "start music", "play song"]):
            song_name = cmd.replace("play music", "").replace("play song", "").replace("play", "").strip()
            if song_name:
                success, result = music_player.play_by_name(song_name)
            else:
                if music_player.get_playlist_count() > 0:
                    success, result = music_player.play_random()
                else:
                    return "No songs found in your Music folder."
            if success:
                return f"Now playing {result}"
            else:
                return f"Could not play song: {result}"

        elif "pause music" in cmd or "pause song" in cmd:
            if music_player.pause():
                return "Music paused"
            return "No music is playing"

        elif "resume music" in cmd or "resume song" in cmd:
            if music_player.resume():
                return "Music resumed"
            return "No paused music to resume"

        elif "stop music" in cmd or "stop song" in cmd:
            if music_player.stop():
                return "Music stopped"
            return "No music is playing"

        elif "next song" in cmd or "next track" in cmd:
            success, result = music_player.next()
            if success:
                return f"Now playing {result}"
            return "No more songs in playlist"

        elif "previous song" in cmd or "previous track" in cmd:
            success, result = music_player.previous()
            if success:
                return f"Now playing {result}"
            return "No previous song"

        elif "shuffle music" in cmd or "random song" in cmd:
            if music_player.get_playlist_count() > 0:
                success, result = music_player.play_random()
                if success:
                    return f"Playing random song: {result}"
                return "Could not shuffle"
            return "No songs in your Music folder"

        elif "what song is playing" in cmd or "current song" in cmd:
            current = music_player.get_current_song()
            if current:
                return f"Currently playing: {current}"
            return "No song is currently playing"

        # ---------- File Management ----------
        elif "create folder" in cmd:
            match = re.search(r"create folder (?:called|named) (.+)", cmd)
            if match:
                folder_name = match.group(1).strip()
                os.mkdir(folder_name)
                return f"Folder '{folder_name}' created"
            else:
                return "Please specify folder name after 'create folder called'"
        elif "delete file" in cmd:
            match = re.search(r"delete file (.+)", cmd)
            if match and not confirmed:
                return confirm_dangerous_action(command, core)
            elif match:
                path = match.group(1).strip()
                if os.path.exists(path):
                    os.remove(path)
                    return f"Deleted {path}"
                else:
                    return f"File {path} not found"
        elif "rename" in cmd and "to" in cmd:
            parts = cmd.split(" to ")
            if len(parts) == 2:
                old = parts[0].replace("rename", "").strip()
                new = parts[1].strip()
                if os.path.exists(old):
                    os.rename(old, new)
                    return f"Renamed to {new}"
                else:
                    return f"{old} not found"

        # ---------- Screen Automation ----------
        elif "take screenshot" in cmd:
            automation.take_screenshot()
            return "Screenshot saved to Desktop"
        elif "start screen recording" in cmd:
            automation.start_recording()
            return "Screen recording started"
        elif "stop screen recording" in cmd:
            automation.stop_recording()
            return "Screen recording saved"

        # ---------- AI Chat ----------
        elif any(phrase in cmd for phrase in ["what is", "who is", "explain", "tell me", "write a", "define"]):
            response = ai_chat.ask_ai(command)
            speak(response)
            return response

        # ---------- Task Automation ----------
        elif "coding workspace" in cmd:
            automation.coding_workspace()
            return "Opening coding workspace"
        elif "daily productivity" in cmd:
            automation.daily_productivity()
            return "Starting daily productivity setup"

        # ---------- Smart Memory ----------
        elif "remember that" in cmd:
            memory.remember_preference(cmd)
            return "I'll remember that."
        elif "what do you remember" in cmd:
            data = memory.get_all_memories()
            return data if data else "I don't remember anything yet."

        # ---------- Default ----------
        else:
            if "." in cmd and " " not in cmd and not cmd.startswith("open"):
                webbrowser.open(f"https://{cmd}")
                return f"Opening {cmd} in browser"
            else:
                fallback = ai_chat.ask_ai(command)
                if fallback and "API key not set" not in fallback and len(fallback) > 5:
                    speak(fallback)
                    return fallback
                else:
                    msg = "Command not recognized. Please try again."
                    speak(msg)
                    return msg

    except Exception as e:
        error_msg = f"Sorry, an error occurred: {str(e)}"
        print(f"Command execution error: {e}")
        speak("Sorry, something went wrong while processing that command.")
        return error_msg