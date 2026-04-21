import tkinter as tk
from tkinter import messagebox
from gui.dashboard import launch_dashboard

def start_login():
    root = tk.Tk()
    root.title("Login - Cyber Toolkit")
    root.geometry("400x300")
    root.configure(bg="#0f172a")

    tk.Label(root, text="🔐 Login", font=("Arial", 16, "bold"), fg="white", bg="#0f172a").pack(pady=20)

    tk.Label(root, text="Username", fg="white", bg="#0f172a").pack()
    username_entry = tk.Entry(root)
    username_entry.pack(pady=5)

    tk.Label(root, text="Password", fg="white", bg="#0f172a").pack()
    password_entry = tk.Entry(root, show="*")
    password_entry.pack(pady=5)

    def login():
        username = username_entry.get()
        password = password_entry.get()

        if username == "sunil" and password == "1234":
            messagebox.showinfo(
                "SYSTEM ACCESS",
                "🟢 ACCESS GRANTED\n\n"
                "Welcome Back, Mr. Sunil Choudhary 🚀\n\n"
                "Initializing Advanced Cyber Toolkit...\n"
                "✔ Modules Loaded\n"
                "✔ Security Systems Active\n\n"
                "⚡ Ready for Cyber Operations ⚡"
            )
            root.destroy()
            launch_dashboard()
        else:
            messagebox.showerror("Error", "Invalid Credentials ❌")

    tk.Button(root, text="Login", command=login).pack(pady=20)

    root.mainloop()
