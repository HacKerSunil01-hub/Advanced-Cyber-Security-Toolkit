import tkinter as tk
from tools.network.port_scanner import scan_ports

def open_port_scanner_tool():
    win = tk.Toplevel()
    win.title("Port Scanner")
    win.geometry("500x500")

    tk.Label(win, text="Enter Target IP:").pack(pady=5)
    ip_entry = tk.Entry(win, width=40)
    ip_entry.pack(pady=5)
    ip_entry.insert(0, "127.0.0.1")

    tk.Label(win, text="Start Port:").pack(pady=5)
    start_entry = tk.Entry(win, width=20)
    start_entry.pack(pady=5)
    start_entry.insert(0, "1")

    tk.Label(win, text="End Port:").pack(pady=5)
    end_entry = tk.Entry(win, width=20)
    end_entry.pack(pady=5)
    end_entry.insert(0, "100")

    output = tk.Text(win, height=15, width=60)
    output.pack(pady=10)

    def run_scan():
        ip = ip_entry.get().strip()
        start_port = start_entry.get().strip()
        end_port = end_entry.get().strip()

        output.delete("1.0", tk.END)

        if not ip:
            output.insert(tk.END, "⚠️ Enter IP Address")
            return

        results = scan_ports(ip, start_port, end_port)

        if results == ["Invalid port range"]:
            output.insert(tk.END, "❌ Invalid port range")
            return

        if len(results) == 0:
            output.insert(tk.END, "No open ports found.")
        else:
            output.insert(tk.END, "Open Ports:\n")
            for port in results:
                output.insert(tk.END, f"Port {port} is open\n")

    tk.Button(win, text="Scan Ports", command=run_scan).pack(pady=10)
