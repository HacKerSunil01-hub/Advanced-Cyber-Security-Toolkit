import tkinter as tk
from tools.system.wordlist_generator import generate_wordlist

def open_wordlist_tool():
    win = tk.Toplevel()
    win.title("Smart Wordlist Generator")
    win.geometry("900x650")
    win.configure(bg="#0f172a")

    tk.Label(
        win,
        text="🧠 Smart Wordlist Generator",
        font=("Arial", 16, "bold"),
        fg="white",
        bg="#0f172a"
    ).pack(pady=10)

    # INPUT SECTION 
    input_frame = tk.Frame(win, bg="#0f172a")
    input_frame.pack(pady=10)

    tk.Label(input_frame, text="Name:", fg="white", bg="#0f172a").grid(row=0, column=0, padx=5, pady=5)
    name_entry = tk.Entry(input_frame, width=30)
    name_entry.grid(row=0, column=1, padx=5)

    tk.Label(input_frame, text="DOB (DDMMYYYY):", fg="white", bg="#0f172a").grid(row=1, column=0, padx=5, pady=5)
    dob_entry = tk.Entry(input_frame, width=30)
    dob_entry.grid(row=1, column=1, padx=5)

    tk.Label(input_frame, text="City:", fg="white", bg="#0f172a").grid(row=2, column=0, padx=5, pady=5)
    city_entry = tk.Entry(input_frame, width=30)
    city_entry.grid(row=2, column=1, padx=5)

    # OUTPUT STATUS 
    output = tk.Text(win, height=3, width=80)
    output.pack(pady=10)

    # PREVIEW BOX
    preview_box = tk.Text(win, height=20, width=100)
    preview_box.pack(pady=10)

    last_path = {"path": ""}

    # GENERATE
    def generate():
        name = name_entry.get().strip()
        dob = dob_entry.get().strip()
        city = city_entry.get().strip()

        output.delete("1.0", tk.END)
        preview_box.delete("1.0", tk.END)

        if not name or not dob or not city:
            output.insert(tk.END, "⚠️ Please fill all fields")
            return

        path, count = generate_wordlist(name, dob, city)
        last_path["path"] = path

        output.insert(
            tk.END,
            f"✅ Wordlist Generated\n📁 {path}\n🔢 Total Words: {count}"
        )

    # VIEW WORDLIST
    def view():
        preview_box.delete("1.0", tk.END)

        path = last_path["path"]

        if not path:
            output.insert(tk.END, "\n⚠️ No wordlist generated yet")
            return

        try:
            with open(path, "r") as f:
                data = f.read()

            preview_box.insert(tk.END, data)

        except Exception as e:
            output.insert(tk.END, f"\n❌ Error: {e}")

    # BUTTONS
    tk.Button(win, text="Generate Wordlist", width=25, command=generate).pack(pady=5)
    tk.Button(win, text="View Wordlist", width=25, command=view).pack(pady=5)
