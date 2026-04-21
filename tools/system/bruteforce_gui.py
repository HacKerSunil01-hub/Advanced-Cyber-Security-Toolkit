import tkinter as tk
from tools.system.bruteforce_simulator import brute_force, load_wordlist

def open_bruteforce_tool():
    win = tk.Toplevel()
    win.title("Brute Force Simulator")
    win.geometry("600x500")

    tk.Label(win, text="Enter Target Password:").pack(pady=5)
    password_entry = tk.Entry(win, width=40, show="*")
    password_entry.pack(pady=5)

    tk.Label(win, text="Wordlist File (optional):").pack(pady=5)
    file_entry = tk.Entry(win, width=50)
    file_entry.pack(pady=5)
    file_entry.insert(0, "wordlist.txt")

    tk.Label(win, text="OR Wordlist (comma separated):").pack(pady=5)
    wordlist_entry = tk.Entry(win, width=60)
    wordlist_entry.pack(pady=5)
    wordlist_entry.insert(0, "1234,password,admin,root")

    output = tk.Text(win, height=12, width=70)
    output.pack(pady=10)

    def run_attack():
        password = password_entry.get().strip()
        file_path = file_entry.get().strip()
        manual_words = wordlist_entry.get().strip()

        output.delete("1.0", tk.END)

        if not password:
            output.insert(tk.END, "⚠️ Enter target password")
            return

        # Try file-based wordlist first
        words = load_wordlist(file_path)

        if not words:
            words = manual_words.split(",")

        result = brute_force(password, words)
        output.insert(tk.END, result)

    tk.Button(win, text="Start Attack", command=run_attack).pack(pady=10)
