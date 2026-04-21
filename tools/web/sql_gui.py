import tkinter as tk
from tools.web.sql_detector import test_sql_injection
from core.report_generator import generate_report
from datetime import datetime

def open_sql_tool():
    win = tk.Toplevel()
    win.title("SQL Injection Tester")
    win.geometry("650x600")

    # ⏱ Start time
    start_time = datetime.now()

    tk.Label(win, text="Select Target URL:", font=("Arial", 12)).pack(pady=5)

    # Predefined URLs (MENU)
    url_options = [
    "http://127.0.0.1:8080/?id=1",
    "http://127.0.0.1:8080/test?id=1",
    "http://www.itsecgames.com/?id=2",
    "http://testphp.vulnweb.com/listproducts.php?cat=1",
    "http://testphp.vulnweb.com/artists.php?artist=1",
    "http://httpbin.org/get?test=1",

    ] 

    selected_url = tk.StringVar()
    selected_url.set(url_options[0])

    url_menu = tk.OptionMenu(win, selected_url, *url_options)
    url_menu.config(width=60)
    url_menu.pack(pady=5)

    tk.Label(win, text="OR Enter Custom URL:").pack(pady=5)

    url_entry = tk.Entry(win, width=70)
    url_entry.pack(pady=5)

    # Status Label (TIME DISPLAY)
    status_label = tk.Label(win, text="", font=("Arial", 10, "bold"))
    status_label.pack(pady=5)

    # Start time (GREEN)
    status_label.config(
        text=f"🟢 Started at {start_time.strftime('%H:%M:%S')}",
        fg="green"
    )

    output = tk.Text(win, height=15, width=80)
    output.pack(pady=10)

    global last_result
    last_result = ""

    def run_test():
        global last_result

        url = url_entry.get().strip()

        if not url:
            url = selected_url.get()

        output.delete("1.0", tk.END)

        if not url:
            output.insert(tk.END, "⚠️ Please enter or select URL")
            return

        # ✅ Auto fix http
        if not url.startswith("http"):
            url = "http://" + url

        # ✅ Parameter check
        if "=" not in url:
            output.insert(tk.END, "⚠️ URL must contain parameter (?id=1)")
            return

        result = test_sql_injection(url)
        output.insert(tk.END, result)

        last_result = result

    def save_result():
        if last_result:
            msg = generate_report(last_result, "sql_report.txt")
            output.insert(tk.END, "\n\n" + msg)
        else:
            output.insert(tk.END, "\n⚠️ No result to save")

    # Close event (END TIME)
    def on_close():
        end_time = datetime.now()
        duration = end_time - start_time

        status_label.config(
            text=f"🔴 Closed at {end_time.strftime('%H:%M:%S')} | ⏱ {duration}",
            fg="red"
        )

        win.after(1500, win.destroy)

    win.protocol("WM_DELETE_WINDOW", on_close)

    tk.Button(win, text="Run Test", command=run_test).pack(pady=5)
    tk.Button(win, text="Save Report", command=save_result).pack(pady=5)
