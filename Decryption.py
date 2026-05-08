import os                         # Used for file/folder operations
from cryptography.fernet import Fernet   # Used for encryption/decryption
import tkinter as tk             # Used for GUI popup window
from tkinter import messagebox   # Used for popup messages

files = []   # List to store file paths

# Walk through all folders/files inside the test folder
for foldername, subfolders, filenames in os.walk("./test"):

    # Loop through every file found
    for file in filenames:

        # Skip these files
        if file == "unread.py" or file == "thekey.key" or file == "read.py":
            continue

        # Create full file path
        filepath = os.path.join(foldername, file)

        # Add file path to list
        files.append(filepath)

# Print all collected file paths
print(files)

# Path where the encryption key is stored
hidden_folder = os.path.join(
    os.environ['USERPROFILE'],   # Current Windows user folder
    "AppData",
    "Local",
    "MyHiddenKeys"
)

# Full path of the key file
key_path = os.path.join(hidden_folder, "thekey.key")

# Open and read the secret key
with open(key_path, "rb") as key:
    secretkey = key.read()

# Loop through every file
for file in files:

    # Open encrypted file in binary read mode
    with open(file, "rb") as thefile:
        contents = thefile.read()

    # Decrypt file contents using the secret key
    content_dec = Fernet(secretkey).decrypt(contents)

    # Open file again in binary write mode
    with open(file, "wb") as thefile:

        # Write decrypted data back into the file
        thefile.write(content_dec)

# Console message
print("Congratulations, your files are now decrypted")

# Create hidden tkinter window
root = tk.Tk()
root.withdraw()

# Show popup message
messagebox.showinfo(
    "Decryption Complete",
    "All your files have been decrypted!"
)
