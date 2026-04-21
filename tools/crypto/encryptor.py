from cryptography.fernet import Fernet
import os

KEY_FILE = "tools/crypto/secret.key"

def generate_key():
    if not os.path.exists(KEY_FILE):
        key = Fernet.generate_key()
        with open(KEY_FILE, "wb") as f:
            f.write(key)

def load_key():
    return open(KEY_FILE, "rb").read()

def encrypt_text(text):
    generate_key()
    key = load_key()
    f = Fernet(key)
    return f.encrypt(text.encode())

def decrypt_text(encrypted_text):
    key = load_key()
    f = Fernet(key)
    return f.decrypt(encrypted_text).decode()
