
# Kairo — AI Memory Wallet

A voice-enabled, biometric-verified AI credential guardian that securely stores passwords and IDs, logs exact timestamps and user-specific fingerprint signatures for every change, permanently deletes outdated passwords on update, and coaches users to recall credentials through spoken memory cues.

## Meet Kairo

**Kairo** is a dedicated AI Memory Guardian designed to protect sensitive credentials while helping you remember them naturally. Instead of cold text lists or unsafe browser notes, Kairo verifies your fingerprint signature, speaks personalized memory cues aloud before revealing credentials, and maintains a strict audit log of who created or modified every entry.

## Key Features

* **Spoken Voice Reminders (Text-to-Speech):** Kairo speaks memory hints, IDs, and passwords aloud upon verified request using offline voice synthesis.
* **Automatic Old-Password Deletion & Timestamps:** Overwrites and permanently deletes old passwords whenever an entry is updated, recording the exact date and time (`YYYY-MM-DD HH:MM:SS`) of the change.
* **Biometric Fingerprint Audit Signatures:** Links every creation and modification event to a unique hardware-verified user fingerprint ID (`created_by` and `updated_by`) without storing raw biometric images.
* **AI Memory Coaching:** Helps users recall complex passwords through personalized stories and cues first, only speaking full credentials aloud when explicitly requested.
* **Zero-Knowledge Local Encryption:** Encrypts all stored credentials locally on the user's device using AES-based Fernet encryption so raw passwords never leave the machine.

## Files in This Repository

* `kairo_wallet.py` — Working Python prototype featuring Kairo's voice interface, local encryption, automatic password replacement, and biometric user audit logs.
* `requirements.txt` — Required Python libraries (`cryptography` and `pyttsx3`).
* `LICENSE` — Copyright and usage terms.

## Copyright

Copyright © 2026 DARA TAYLOR. All rights reserved.
