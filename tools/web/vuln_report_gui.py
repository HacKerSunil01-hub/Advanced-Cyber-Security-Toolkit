import tkinter as tk
from datetime import datetime
from tools.web.vuln_report import generate_vulnerability_report
from core.report_generator import generate_report

def open_vuln_report_tool():
    win = tk.Toplevel()
    win.title("Vulnerability Report Generator")
    win.geometry("800x650")
    win.configure(bg="#0f172a")

    start_time = datetime.now()

    tk.Label(
        win,
        text="🛡 Vulnerability Report Generator",
        font=("Arial", 14, "bold"),
        fg="cyan",
        bg="#0f172a"
    ).pack(pady=10)

    tk.Label(
        win,
        text="Enter Target URL:",
        fg="white",
        bg="#0f172a"
    ).pack(pady=5)

    url_entry = tk.Entry(win, width=70)
    url_entry.pack(pady=5)
    url_entry.insert(0, "https://example.com?id=1")

    status = tk.Label(win, bg="#0f172a")
    status.pack()
    status.config(
        text=f"🟢 Started at {start_time.strftime('%H:%M:%S')}",
        fg="green"
    )

    output = tk.Text(win, height=25, width=95)
    output.pack(pady=10)

    global last_vuln_report
    last_vuln_report = ""

    def run_report():
        global last_vuln_report

        url = url_entry.get().strip()
        output.delete("1.0", tk.END)

        if not url:
            output.insert(tk.END, "⚠️ Please enter a URL")
            return

        result = generate_vulnerability_report(url)
        output.insert(tk.END, result)

        last_vuln_report = result

    def save_report():
        if last_vuln_report:
            msg = generate_report(last_vuln_report, "vulnerability_report.txt")
            output.insert(tk.END, "\n\n" + msg)
        else:
            output.insert(tk.END, "\n⚠️ No report to save")

    def on_close():
        end_time = datetime.now()
        duration = end_time - start_time

        status.config(
            text=f"🔴 Closed at {end_time.strftime('%H:%M:%S')} | ⏱ {duration}",
            fg="red"
        )

        win.after(1500, win.destroy)

    win.protocol("WM_DELETE_WINDOW", on_close)

    tk.Button(win, text="Generate Report", width=20, command=run_report).pack(pady=5)
    tk.Button(win, text="Save Report", width=20, command=save_report).pack(pady=5)
