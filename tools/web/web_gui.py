import tkinter as tk
from tools.web.url_scanner import scan_url
from core.logger import log_action

def open_web_tool():
    win = tk.Toplevel()
    win.title("Web Security Tool")
    win.geometry("600x500")
    win.configure(bg="#0f172a")

    tk.Label(
        win,
        text="🌐 Web Security Scanner",
        font=("Arial", 14, "bold"),
        fg="white",
        bg="#0f172a"
    ).pack(pady=10)

    tk.Label(win, text="Enter URL:", fg="white", bg="#0f172a").pack()
    url_entry = tk.Entry(win, width=50)
    url_entry.pack(pady=5)
    url_entry.insert(0, "https://example.com")

    output = tk.Text(win, height=15, width=70)
    output.pack(pady=10)

    def scan():
        url = url_entry.get().strip()
        output.delete("1.0", tk.END)

        if not url.startswith("http"):
            output.insert(tk.END, "⚠️ Please enter valid URL (http/https)")
            log_action("Web scan failed: invalid URL")
            return

        log_action(f"Web scan started: {url}")

        result = scan_url(url)

        if "error" in result:
            output.insert(tk.END, f"❌ Error: {result['error']}")
            log_action(f"Web scan failed: {result['error']}")
        else:
            output.insert(tk.END, f"Status Code: {result['status_code']}\n")
            output.insert(tk.END, f"Response Time: {result['response_time']} sec\n")
            output.insert(tk.END, f"Server: {result['server']}\n")
            output.insert(tk.END, f"Content-Type: {result['content_type']}\n")

            log_action(f"Web scan success: {url}")

    tk.Button(win, text="Scan Website", width=20, command=scan).pack(pady=5)
