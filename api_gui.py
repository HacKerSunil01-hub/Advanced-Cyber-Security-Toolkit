import tkinter as tk
from tkinter import ttk
import json

from tools.web.api_tester import send_request
from core.logger import log_action


def open_api_tool():
    win = tk.Toplevel()
    win.title("API Tester")
    win.geometry("700x600")
    win.configure(bg="#0f172a")

    # Title
    tk.Label(
        win,
        text="🌐 API Tester (GET / POST)",
        font=("Arial", 14, "bold"),
        fg="white",
        bg="#0f172a"
    ).pack(pady=10)

    # URL input
    tk.Label(win, text="Enter API URL:", fg="white", bg="#0f172a").pack()
    url_entry = tk.Entry(win, width=60)
    url_entry.pack(pady=5)
    url_entry.insert(0, "https://jsonplaceholder.typicode.com/posts/1")

    # Method dropdown
    tk.Label(win, text="Select Method:", fg="white", bg="#0f172a").pack()
    method_var = tk.StringVar(value="GET")
    method_dropdown = ttk.Combobox(win, textvariable=method_var, values=["GET", "POST"])
    method_dropdown.pack(pady=5)

    # JSON input (for POST)
    tk.Label(win, text="JSON Body (for POST):", fg="white", bg="#0f172a").pack()
    json_input = tk.Text(win, height=5, width=70)
    json_input.pack(pady=5)
    json_input.insert("1.0", '{"title": "test", "body": "hello", "userId": 1}')

    # Output box
    output = tk.Text(win, height=15, width=80)
    output.pack(pady=10)

    def send_api():
        url = url_entry.get().strip()
        method = method_var.get()

        output.delete("1.0", tk.END)

        if not url.startswith("http"):
            output.insert(tk.END, "⚠️ Enter valid URL (http/https)")
            log_action("API failed: invalid URL")
            return

        data = None

        if method == "POST":
            try:
                data = json.loads(json_input.get("1.0", tk.END))
            except:
                output.insert(tk.END, "❌ Invalid JSON format")
                log_action("API failed: invalid JSON")
                return

        log_action(f"API request started: {method} {url}")

        result = send_request(url, method, data)

        if "error" in result:
            output.insert(tk.END, f"❌ Error: {result['error']}")
            log_action(f"API error: {result['error']}")
        else:
            output.insert(tk.END, f"Status Code: {result['status_code']}\n\n")
            output.insert(tk.END, "Response Body:\n")
            output.insert(tk.END, result["body"])

            log_action(f"API success: {method} {url}")

    # Button
    tk.Button(win, text="Send Request", width=20, command=send_api).pack(pady=5)
