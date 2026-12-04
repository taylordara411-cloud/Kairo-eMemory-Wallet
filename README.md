# My Memory eWallet

> **Launch & Download Personal Web App:** [Open My Memory eWallet](https://github.io)

**My Memory eWallet** is a modern, voice-biometric AI credential guardian designed for personal use on any phone, laptop, or computer. It verifies users by their voice passphrase (with a Last-4 SSN fallback), discovers authorized app logins with user permission, permanently deletes old passwords when updated, and coaches users through spoken hints or full credential reminders.

## Key Features

* **Voice Biometric Sign-In & Last-4 SSN Verification:** Sign in using your personal spoken voice passphrase—no fingerprint scanner required. If your voice cannot be verified, the wallet securely falls back to verifying the last 4 digits of your Social Security number.
* **Interactive Memory Coaching:** After sign-in or whenever you request assistance, the AI asks: *"Do you need help with your password, or do you need help with a hint to remember?"*
* **Customizable Spoken Voice Output:** Choose between a **Woman's** or **Man's** voice and adjust speaking speed (slow, normal, or fast) with character-by-character password pronunciation.
* **Permission-Based App Discovery Scanner:** Scans authorized browser and device app connectors for accounts with password access and asks your permission before storing each credential.
* **Automatic Old-Password Deletion & Audit Timestamps:** Permanently deletes outdated passwords on update while logging the exact date and time (`YYYY-MM-DD HH:MM:SS`) and voice profile signature of who created or modified each entry.
* **Downloadable & Shareable Personal Edition:** Anyone can open the live web app or click **Download / Share** to save a standalone personal copy on their own phone, tablet, or computer.

## Files in This Repository

* `index.html` — Modern glassmorphic web and mobile interface with live microphone voice sign-in, Last-4 SSN backup, app scanner, and one-click personal download.
* `my_memory_ewallet.py` — Standalone Python prototype with local AES encryption, voice passphrase authentication, Last-4 SSN fallback, and offline text-to-speech.
* `requirements.txt` — Required Python packages (`cryptography` and `pyttsx3`).
* `.gitignore` — Protects sensitive local encryption keys and vault files from being uploaded publicly.
* `LICENSE` — Copyright and personal-use sharing terms.

## Copyright & Personal Use

Copyright © 2026 DARA TAYLOR. All rights reserved.

Individuals are welcome to download and use **My Memory eWallet** for their own personal, non-commercial use.
