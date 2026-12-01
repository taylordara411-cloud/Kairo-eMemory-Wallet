# Kairo — AI Memory Wallet

> **Live Web & Mobile Demo:** [Launch Kairo AI Memory Wallet](https://github.io)

A voice-enabled, biometric-verified AI credential guardian that securely stores passwords and IDs, logs exact timestamps and user-specific fingerprint signatures for every change, permanently deletes outdated passwords on update, and coaches users to recall credentials through spoken memory cues.

## Meet Kairo

**Kairo** is a dedicated AI Memory Guardian designed to protect sensitive credentials while helping you remember them naturally. Instead of cold text lists or unsafe browser notes, Kairo verifies your fingerprint signature, speaks personalized memory cues aloud before revealing credentials, and maintains a strict audit log of who created or modified every entry.

## Key Features

* **Customizable Spoken Voice Reminders:** Choose between a **Woman's** or **Man's** voice and adjust the speaking speed (slow, normal, or fast) so Kairo reads memory cues and character-spaced passwords clearly.
* **Automatic Old-Password Deletion & Timestamps:** Overwrites and permanently deletes old passwords whenever an entry is updated, recording the exact date and time (`YYYY-MM-DD HH:MM:SS`) of the change.
* **Biometric Fingerprint Audit Signatures:** Links every creation and modification event to a unique hardware-verified user fingerprint ID (`created_by` and `updated_by`) without storing raw biometric images.
* **AI Memory Coaching:** Helps users recall complex passwords through personalized stories and cues first, only speaking full credentials aloud when explicitly requested.
* **Zero-Knowledge Local Encryption:** Encrypts all stored credentials locally on the user's device using AES-based Fernet encryption so raw passwords never leave the machine.

## Files in This Repository

* `index.html` — Interactive web and mobile interface prototype with live voice speed and gender selection.
* `kairo_wallet.py` — Working Python prototype featuring Kairo's offline voice interface, local encryption, automatic password replacement, and biometric user audit logs.
* `requirements.txt` — Required Python libraries (`cryptography` and `pyttsx3`).
* `.gitignore` — Protects sensitive local encryption keys and vault files from being uploaded publicly.
* `LICENSE` — Copyright and usage terms.

## Copyright

Copyright © 2026 DARA TAYLOR. All rights reserved.

