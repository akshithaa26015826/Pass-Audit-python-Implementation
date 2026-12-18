import json
import os
import shutil
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FOLDER = os.path.join(BASE_DIR, "data")
ACCOUNT_FILE = os.path.join(DATA_FOLDER, "accounts.json")


def load_accounts():
    os.makedirs(DATA_FOLDER, exist_ok=True)

    if not os.path.exists(ACCOUNT_FILE):
        return {}

    try:
        with open(ACCOUNT_FILE, "r") as file:
            data = json.load(file)
            if isinstance(data, dict):
                return data
            raise ValueError("accounts.json has an unexpected format")
    except (json.JSONDecodeError, ValueError, OSError):
        # Keep a copy of the broken file so data isn't silently lost
        backup = ACCOUNT_FILE + datetime.now().strftime(".corrupt_%Y%m%d_%H%M%S")
        try:
            shutil.copy(ACCOUNT_FILE, backup)
            print(f"Warning: accounts file was unreadable. Backup saved to {backup}")
        except OSError:
            print("Warning: accounts file was unreadable.")
        return {}


def save_accounts(accounts):
    os.makedirs(DATA_FOLDER, exist_ok=True)

    # Write to a temp file first, then swap it in, so a crash mid-write
    # can't leave a half-written accounts.json
    temp_file = ACCOUNT_FILE + ".tmp"
    with open(temp_file, "w") as file:
        json.dump(accounts, file, indent=4)
    os.replace(temp_file, ACCOUNT_FILE)