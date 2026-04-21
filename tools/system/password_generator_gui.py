import tkinter as tk
from datetime import datetime
from tools.system.password_generator import generate_password

def open_password_generator():
    win = tk.Toplevel()
    win.title("Password Generator")
    win.geometry("500x400")
    win.configure(bg="#0f172a")

    start_time = datetime.now()

    tk.Label(
        win,
        text="🔐 Password Generator",
        font=("Arial", 14, "bold"),
        fg="cyan",
        bg="#0f172a"
    ).pack(pady=10)

    tk.Label(
        win,
        text="Enter Length:",
        fg="white",
        bg="#0f172a"
    ).pack(pady=5)

    length_entry = tk.Entry(win)
    length_entry.pack(pady=5)
    length_entry.insert(0, "16")

    output = tk.Entry(win, width=40, font=("Arial", 16))
    output.pack(pady=10)

    status = tk.Label(win, bg="#0f172a")
    status.pack()
    status.config(
        text=f"🟢 Started at {start_time.strftime('%H:%M:%S')}",
        fg="green"
    )

    def generate():
        try:
            length = int(length_entry.get())
            password = generate_password(length)
            output.delete(0, tk.END)
            output.insert(0, password)
        except:
            output.delete(0, tk.END)
            output.insert(0, "❌ Invalid input")

    def on_close():
        end_time = datetime.now()
        duration = end_time - start_time

        status.config(
            text=f"🔴 Closed at {end_time.strftime('%H:%M:%S')} | ⏱ {duration}",
            fg="red"
        )

        win.after(1500, win.destroy)

    win.protocol("WM_DELETE_WINDOW", on_close)

    tk.Button(win, text="Generate Password", command=generate).pack(pady=10)
