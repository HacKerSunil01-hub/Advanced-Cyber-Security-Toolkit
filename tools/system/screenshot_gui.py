import tkinter as tk
from PIL import Image, ImageTk
from tools.system.screenshot_tool import take_screenshot, get_last_screenshot

def open_screenshot_tool():
    win = tk.Toplevel()
    win.title("Screenshot Tool")
    win.geometry("1100x800")
    win.configure(bg="#0f172a")

    tk.Label(
        win,
        text="📸 Screenshot Tool",
        font=("Arial", 16, "bold"),
        fg="white",
        bg="#0f172a"
    ).pack(pady=10)

    output = tk.Text(win, height=4, width=90)
    output.pack(pady=10)

    preview_label = tk.Label(win, bg="black")
    preview_label.pack(pady=15)

    def capture():
        result = take_screenshot()
        output.delete("1.0", tk.END)
        output.insert(tk.END, result)

    def preview():
        path = get_last_screenshot()

        output.delete("1.0", tk.END)

        if not path:
            output.insert(tk.END, "⚠️ No screenshot available. Take one first.")
            return

        try:
            img = Image.open(path)

            # Bigger preview while keeping aspect ratio
            img.thumbnail((950, 600))

            photo = ImageTk.PhotoImage(img)

            preview_label.config(image=photo)
            preview_label.image = photo

            output.insert(tk.END, f"👁 Preview loaded:\n{path}")

        except Exception as e:
            output.insert(tk.END, f"❌ Preview error: {e}")

    tk.Button(win, text="Take Screenshot", width=22, command=capture).pack(pady=5)
    tk.Button(win, text="Preview Last Screenshot", width=22, command=preview).pack(pady=5)
