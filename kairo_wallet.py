import json
import os
import uuid
from datetime import datetime
from cryptography.fernet import Fernet
import pyttsx3

KEY_FILE = "kairo_wallet.key"
VAULT_FILE = "kairo_vault.enc"
USERS_FILE = "biometric_users.json"


def load_or_create_key() -> bytes:
    """Loads the local encryption key or generates one on first run."""
    if not os.path.exists(KEY_FILE):
        key = Fernet.generate_key()
        with open(KEY_FILE, "wb") as f:
            f.write(key)
    with open(KEY_FILE, "rb") as f:
        return f.read()


cipher = Fernet(load_or_create_key())
speaker = pyttsx3.init()

# Default voice settings (slower, clearer pace: ~135 words per minute)
speaker.setProperty("rate", 135)


def configure_voice():
    """Lets the user choose a Man's or Woman's voice and set Kairo's speaking speed."""
    print("\n--- Kairo Voice Preferences ---")
    gender = input("Choose voice style — [woman] or [man] (default: woman): ").strip().lower()
    speed = input("Choose speaking speed — [slow], [normal], or [fast] (default: slow): ").strip().lower()

    # Set speech speed (words per minute)
    speed_map = {
        "slow": 125,
        "normal": 165,
        "fast": 205,
    }
    chosen_rate = speed_map.get(speed, 125)
    speaker.setProperty("rate", chosen_rate)

    # Match available system voices to Man or Woman
    voices = speaker.getProperty("voices")
    female_hints = ("female", "woman", "zira", "samantha", "victoria", "aria", "jenny", "susan", "karen")
    male_hints = ("male", "man", "david", "mark", "alex", "daniel", "fred", "george", "guy")
    hints = male_hints if gender == "man" else female_hints

    for voice in voices:
        voice_info = f"{voice.name} {voice.id}".lower()
        if any(hint in voice_info for hint in hints):
            speaker.setProperty("voice", voice.id)
            break

    label = "man's" if gender == "man" else "woman's"
    pace_label = speed if speed in speed_map else "slow"
    kairo_speak(f"Voice configured. I am speaking with a {label} voice at a {pace_label} pace.")


def kairo_speak(text: str):
    """Kairo speaks calmly and clearly using offline text-to-speech."""
    print(f"\n[Kairo]: {text}")
    speaker.say(text)
    speaker.runAndWait()


def load_users() -> dict:
    """Loads registered biometric profiles."""
    if not os.path.exists(USERS_FILE):
        return {}
    with open(USERS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_users(users: dict):
    """Saves registered biometric profiles."""
    with open(USERS_FILE, "w", encoding="utf-8") as f:
        json.dump(users, f, indent=2)


def register_or_verify_biometric() -> dict:
    """
    Simulates WebAuthn / OS Biometric Fingerprint verification.
    Maps each person's fingerprint scan to a unique cryptographic audit ID.
    """
    users = load_users()
    print("\n--- Kairo Biometric Gate ---")
    action = input("Are you a [returning] user or registering a [new] fingerprint? ").strip().lower()

    if action == "new":
        name = input("Enter your name (e.g., Dara Taylor): ").strip()
        first_name = name.split().upper() if name else "USER"
        bio_id = f"FP-{first_name}-{uuid.uuid4().hex[:6].upper()}"
        users[bio_id] = {
            "name": name,
            "registered_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        }
        save_users(users)
        kairo_speak(f"Fingerprint registered for {name}. Your unique audit signature is {bio_id}.")
        return {"bio_id": bio_id, "name": name}

    bio_id = input("Scan fingerprint (enter your Biometric ID, e.g., FP-DARA-XXXXXX): ").strip().upper()
    if bio_id in users:
        user_name = users[bio_id]["name"]
        kairo_speak(f"Fingerprint verified. Welcome back, {user_name}. I am Kairo, your Memory Guardian.")
        return {"bio_id": bio_id, "name": user_name}

    kairo_speak("Fingerprint not recognized. Please register your fingerprint first.")
    return register_or_verify_biometric()


def load_vault() -> dict:
    """Decrypts and loads Kairo's credential vault."""
    if not os.path.exists(VAULT_FILE):
        return {}
    with open(VAULT_FILE, "rb") as f:
        encrypted_data = f.read()
    return json.loads(cipher.decrypt(encrypted_data).decode("utf-8"))


def save_vault(vault: dict):
    """Encrypts and saves Kairo's credential vault."""
    encrypted_data = cipher.encrypt(json.dumps(vault, indent=2).encode("utf-8"))
    with open(VAULT_FILE, "wb") as f:
        f.write(encrypted_data)


def save_or_update_credential(vault: dict, user: dict):
    """Saves a new entry or replaces an existing password while permanently deleting the old one."""
    service = input("Account or ID name (e.g., Bank, Email, Driver License): ").strip().lower()
    login_id = input("Username or ID number: ").strip()
    password = input("Password or PIN: ").strip()
    memory_cue = input("Personal memory cue or story to help you recall it: ").strip()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    signature = f"{user['name']} ({user['bio_id']})"

    if service in vault:
        created_by = vault[service]["created_by"]
        created_at = vault[service]["created_at"]
        vault[service] = {
            "login_id": login_id,
            "password": password,  # Old password is overwritten and permanently deleted
            "memory_cue": memory_cue,
            "created_by": created_by,
            "created_at": created_at,
            "updated_by": signature,
            "updated_at": timestamp,
        }
        save_vault(vault)
        kairo_speak(
            f"I have updated {service} and permanently deleted the old password. "
            f"Change logged on {timestamp} by {user['name']}."
        )
    else:
        vault[service] = {
            "login_id": login_id,
            "password": password,
            "memory_cue": memory_cue,
            "created_by": signature,
            "created_at": timestamp,
            "updated_by": signature,
            "updated_at": timestamp,
        }
        save_vault(vault)
        kairo_speak(
            f"Saved {service} safely in your vault on {timestamp}, "
            f"signed with {user['name']}'s fingerprint ID."
        )


def recall_credential(vault: dict):
    """Helps the user remember via memory coaching first, then speaks credentials on confirmation."""
    service = input("Which account or ID would you like me to help you remember? ").strip().lower()
    if service not in vault:
        kairo_speak(f"I do not see an entry for {service} in your vault yet.")
        return

    entry = vault[service]
    kairo_speak(f"Let's jog your memory for {service}. Your cue is: {entry['memory_cue']}.")
    choice = input("Did that spark your memory, or should I speak the full ID and password? (remembered/speak): ").strip().lower()

    if choice == "speak":
        spaced_password = " ".join(entry["password"])
        kairo_speak(f"For {service}, your ID is {entry['login_id']}, and your password is: {spaced_password}.")
    else:
        kairo_speak("Wonderful! Glad your memory cue worked.")

    print(
        f"\n--- Biometric Audit Log ---\n"
        f"Created by:      {entry['created_by']} on {entry['created_at']}\n"
        f"Last modified:   {entry['updated_by']} on {entry['updated_at']}\n"
    )


if __name__ == "__main__":
    configure_voice()
    active_user = register_or_verify_biometric()

    while True:
        vault_data = load_vault()
        command = input("\nAsk Kairo — [save], [remember], [voice], or [lock]: ").strip().lower()

        if command == "save":
            save_or_update_credential(vault_data, active_user)
        elif command == "remember":
            recall_credential(vault_data)
        elif command == "voice":
            configure_voice()
        elif command == "lock":
            kairo_speak(f"Vault encrypted and locked. Until next time, {active_user['name']}.")
            break
        else:
            print("Type 'save', 'remember', 'voice', or 'lock'.")

