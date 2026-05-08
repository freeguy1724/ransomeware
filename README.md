# File Encryption & Decryption Project

This project encrypts and decrypts files inside a local `test` folder using Python and the `cryptography` library.

## Features

- Encrypt files inside the `test` folder
- Decrypt encrypted files
- Automatically skips:
  - `unread.py`
  - `read.py`
  - `thekey.key`
- Stores encryption key in a hidden folder
- Popup message after encryption/decryption

---

# Project Structure

```text
project-folder/
│
├── test/
│   ├── sample.txt
│   └── otherfiles...
│
├── unread.py
├── read.py
└── README.md
```

---

# Requirements

Install the required package:

```bash
pip install cryptography
```

---

# Encryption Script

File: `unread.py`

This script:

1. Finds files inside the `test` folder
2. Generates an encryption key
3. Saves the key
4. Encrypts all files
5. Shows a popup message

Run:

```bash
python unread.py
```

---

# Decryption Script

File: `read.py`

This script:

1. Reads the saved key
2. Finds encrypted files
3. Decrypts files
4. Shows a popup message

Run:

```bash
python read.py
```

---

# Important Notes

- Use only on test files
- Do not delete the key file
- Without the key, files cannot be decrypted
- Educational purposes only

---

# Technologies Used

- Python
- Cryptography (Fernet)
- Tkinter
- OS Module

---

# Author

Freeguy
