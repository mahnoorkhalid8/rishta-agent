import json
import os

DATA_FILE = "rishta_data.json"

def load_profiles():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)
    
def save_profile(profile):
    profiles = load_profiles()
    profiles.append(profile)
    
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(profiles, f, ensure_ascii=False, indent=2)