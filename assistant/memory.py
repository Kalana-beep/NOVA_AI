import json
import os

MEMORY_FILE = os.path.join(os.path.dirname(__file__), "..", "database", "memory.json")

def _load():
    if not os.path.exists(MEMORY_FILE):
        return {}
    with open(MEMORY_FILE, "r") as f:
        return json.load(f)

def _save(data):
    os.makedirs(os.path.dirname(MEMORY_FILE), exist_ok=True)
    with open(MEMORY_FILE, "w") as f:
        json.dump(data, f, indent=2)

def remember_preference(statement):
    data = _load()
    key = f"pref_{len(data)+1}"
    data[key] = statement
    _save(data)

def get_all_memories():
    data = _load()
    if not data:
        return "No memories stored."
    return "\n".join(f"{k}: {v}" for k, v in data.items())