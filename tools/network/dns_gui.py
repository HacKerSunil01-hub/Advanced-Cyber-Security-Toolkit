import tkinter as tk
from datetime import datetime
from tools.network.dns_lookup import get_dns_info
from core.report_generator import generate_report

def open_dns_tool():
    win = tk.Toplevel()
    win.title("DNS / WHOIS Info Tool")
    win.geometry("700x600")
    win.configure(bg="#0f172a")

    start_time = datetime.now()

    tk.Label(
        win,
        text="DNS / WHOIS Information Tool",
        font=("Arial", 14, "bold"),
        fg="cyan",
        bg="#0f172a"
    ).pack(pady=10)

    tk.Label(
        win,
        text="Enter Domain (example.com):",
        fg="white",
        bg="#0f172a"
    ).pack(pady=5)

    entry = tk.Entry(win, width=60)
    entry.pack(pady=5)

    status = tk.Label(win, bg="#0f172a")
    status.pack()
    status.config(
        text=f"🟢 Started at {start_time.strftime('%H:%M:%S')}",
        fg="green"
    )

    output = tk.Text(win, height=20, width=85)
    output.pack(pady=10)

    global last_dns_result
    last_dns_result = ""

    def run_lookup():
        global last_dns_result

        domain = entry.get().strip()
        output.delete("1.0", tk.END)

        if not domain:
            output.insert(tk.END, "⚠️ Please enter domain")
            return

        result = get_dns_info(domain)
        output.insert(tk.END, result)

        last_dns_result = result

    def save_result():
        if last_dns_result:
            msg = generate_report(last_dns_result, "dns_report.txt")
            output.insert(tk.END, "\n\n" + msg)
        else:
            output.insert(tk.END, "\n⚠️ No result to save")

    def on_close():
        end_time = datetime.now()
        duration = end_time - start_time

        status.config(
            text=f"🔴 Closed at {end_time.strftime('%H:%M:%S')} | ⏱ {duration}",
            fg="red"
        )

        win.after(1500, win.destroy)

    win.protocol("WM_DELETE_WINDOW", on_close)

    tk.Button(win, text="Lookup", width=20, command=run_lookup).pack(pady=5)
    tk.Button(win, text="Save Report", width=20, command=save_result).pack(pady=5)
