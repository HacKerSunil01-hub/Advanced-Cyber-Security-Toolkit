import tkinter as tk
from datetime import datetime
from tools.web.header_analyzer import analyze_headers
from core.report_generator import generate_report

def open_header_tool():
    win = tk.Toplevel()
    win.title("HTTP Security Header Analyzer")
    win.geometry("700x600")
    win.configure(bg="#0f172a")

    start_time = datetime.now()

    tk.Label(
        win,
        text="HTTP Security Header Analyzer",
        font=("Arial", 14, "bold"),
        fg="cyan",
        bg="#0f172a"
    ).pack(pady=10)

    tk.Label(
        win,
        text="Enter URL:",
        fg="white",
        bg="#0f172a"
    ).pack(pady=5)

    url_entry = tk.Entry(win, width=70)
    url_entry.pack(pady=5)
    url_entry.insert(0, "https://example.com")

    status_label = tk.Label(win, text="", font=("Arial", 10, "bold"), bg="#0f172a")
    status_label.pack(pady=5)

    status_label.config(
        text=f"🟢 Started at {start_time.strftime('%H:%M:%S')}",
        fg="green"
    )

    output = tk.Text(win, height=20, width=85)
    output.pack(pady=10)

    global last_header_result
    last_header_result = ""

    def run_analysis():
        global last_header_result

        url = url_entry.get().strip()
        output.delete("1.0", tk.END)

        if not url:
            output.insert(tk.END, "⚠️ Please enter URL")
            return

        if not url.startswith("http"):
            url = "https://" + url

        result = analyze_headers(url)
        output.insert(tk.END, result)
        last_header_result = result

    def save_result():
        if last_header_result:
            msg = generate_report(last_header_result, "header_report.txt")
            output.insert(tk.END, "\n\n" + msg)
        else:
            output.insert(tk.END, "\n⚠️ No result to save")

    def on_close():
        end_time = datetime.now()
        duration = end_time - start_time

        status_label.config(
            text=f"🔴 Closed at {end_time.strftime('%H:%M:%S')} | ⏱ {duration}",
            fg="red"
        )

        win.after(1500, win.destroy)

    win.protocol("WM_DELETE_WINDOW", on_close)

    tk.Button(win, text="Analyze Headers", width=20, command=run_analysis).pack(pady=5)
    tk.Button(win, text="Save Report", width=20, command=save_result).pack(pady=5)
