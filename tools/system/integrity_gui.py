import tkinter as tk
from tkinter import filedialog
from tools.system.file_integrity import calculate_hash
from core.logger import log_action

def open_integrity_tool():
    win = tk.Toplevel()
    win.title("File Integrity Checker")
    win.geometry("500x400")

    file_path = tk.StringVar()

    def browse_file():
        path = filedialog.askopenfilename()
        file_path.set(path)

    def check_file():
        path = file_path.get()

        if path == "":
            result.config(text="⚠️ Please select a file")
            return

        file_hash = calculate_hash(path)

        if file_hash:
            result.config(text=f"Hash:\n{file_hash}")
            log_action(f"Integrity check performed on {path}")
        else:
            result.config(text="❌ File not found")
            log_action("Integrity check failed")

    tk.Button(win, text="Select File", command=browse_file).pack(pady=10)

    tk.Entry(win, textvariable=file_path, width=50).pack(pady=5)

    tk.Button(win, text="Check Integrity", command=check_file).pack(pady=10)

    result = tk.Label(win, text="")
    result.pack(pady=10)
