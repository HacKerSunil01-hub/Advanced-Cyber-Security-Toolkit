import tkinter as tk
from tools.crypto.encryptor import encrypt_text, decrypt_text
from core.logger import log_action

def open_crypto_tool():
    win = tk.Toplevel()
    win.title("Cryptography Tool")
    win.geometry("500x400")
    win.configure(bg="#0f172a")

    # Title
    tk.Label(
        win,
        text="🔐 Cryptography Tool",
        font=("Arial", 14, "bold"),
        fg="white",
        bg="#0f172a"
    ).pack(pady=10)

    # Input Label
    tk.Label(
        win,
        text="Enter Text:",
        fg="white",
        bg="#0f172a"
    ).pack(pady=5)

    entry = tk.Entry(win, width=50)
    entry.pack(pady=5)

    # Output Box
    output = tk.Text(win, height=10, width=55)
    output.pack(pady=10)

    # Encrypt Function
    def do_encrypt():
        text = entry.get().strip()

        if text == "":
            output.delete("1.0", tk.END)
            output.insert(tk.END, "⚠️ Please enter text")
            log_action("Encryption failed: empty input")
            return

        encrypted = encrypt_text(text)

        output.delete("1.0", tk.END)
        output.insert(tk.END, encrypted.decode())

        log_action("Text encrypted successfully")

    # Decrypt Function
    def do_decrypt():
        text = entry.get().strip()

        if text == "":
            output.delete("1.0", tk.END)
            output.insert(tk.END, "⚠️ Please enter encrypted text")
            log_action("Decryption failed: empty input")
            return

        try:
            decrypted = decrypt_text(text.encode())

            output.delete("1.0", tk.END)
            output.insert(tk.END, decrypted)

            log_action("Text decrypted successfully")

        except Exception:
            output.delete("1.0", tk.END)
            output.insert(tk.END, "❌ Invalid encrypted text or wrong key")

            log_action("Decryption failed: invalid input")

    # Buttons
    tk.Button(win, text="Encrypt", width=20, command=do_encrypt).pack(pady=5)
    tk.Button(win, text="Decrypt", width=20, command=do_decrypt).pack(pady=5)
