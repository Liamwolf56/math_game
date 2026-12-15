import json
import os

SAVE_FILE = "progress.json"


def load_progress():
    """Returns a dict like {"1": 3, "2": 1} (level -> best stars)."""
    if not os.path.exists(SAVE_FILE):
        return {}
    try:
        with open(SAVE_FILE, "r") as f:
            return json.load(f)
    except ValueError:
        return {}


def save_stars(progress, level_id, stars):
    """Saves stars only if they beat the old best."""
    key = str(level_id)
    if stars > progress.get(key, 0):
        progress[key] = stars
        with open(SAVE_FILE, "w") as f:
            json.dump(progress, f)
