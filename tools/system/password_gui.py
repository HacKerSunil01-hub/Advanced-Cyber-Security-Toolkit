import tkinter as tk
from tools.system.password_checker import check_strength

def open_password_tool():
    win = tk.Toplevel()
    win.title("Password Strength Checker")
    win.geometry("500x320")
    win.configure(bg="#0f172a")

    tk.Label(
        win,
        text="🔑 Password Strength Checker",
        font=("Arial", 14, "bold"),
        fg="white",
        bg="#0f172a"
    ).pack(pady=15)

    tk.Label(
        win,
        text="Enter Password:",
        fg="white",
        bg="#0f172a"
    ).pack(pady=5)

    # ===== PASSWORD FRAME =====
    password_frame = tk.Frame(win, bg="#0f172a")
    password_frame.pack(pady=5)

    password_entry = tk.Entry(
        password_frame,
        width=30,
        show="*",
        font=("Arial", 12)
    )
    password_entry.pack(side="left", padx=5)

    # ===== TOGGLE PASSWORD =====
    show_password = False

    def toggle_password():
        nonlocal show_password

        if show_password:
            password_entry.config(show="*")
            toggle_btn.config(text="👁")
            show_password = False
        else:
            password_entry.config(show="")
            toggle_btn.config(text="🙈")
            show_password = True

    toggle_btn = tk.Button(
        password_frame,
        text="👁",
        width=3,
        command=toggle_password
    )
    toggle_btn.pack(side="left")

    # ===== OUTPUT =====
    output = tk.Label(
        win,
        text="",
        font=("Arial", 12),
        fg="lightgreen",
        bg="#0f172a"
    )
    output.pack(pady=20)

    # ===== CHECK FUNCTION =====
    def check():
        password = password_entry.get().strip()

        if not password:
            output.config(text="⚠️ Please enter a password")
            return

        result = check_strength(password)
        output.config(text=result)

    tk.Button(
        win,
        text="Check Strength",
        width=20,
        command=check
    ).pack(pady=10)
