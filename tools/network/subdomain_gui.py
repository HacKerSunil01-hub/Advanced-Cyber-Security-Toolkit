import tkinter as tk
from tools.network.subdomain_finder import find_subdomains

def open_subdomain_tool():
    win = tk.Toplevel()
    win.title("Subdomain Finder")
    win.geometry("600x450")

    tk.Label(win, text="Enter Domain (example.com):").pack(pady=5)

    domain_entry = tk.Entry(win, width=50)
    domain_entry.pack(pady=5)

    output = tk.Text(win, height=15, width=70)
    output.pack(pady=10)

    def run_scan():
        domain = domain_entry.get().strip()
        output.delete("1.0", tk.END)

        if not domain:
            output.insert(tk.END, "⚠️ Enter domain")
            return

        result = find_subdomains(domain)

        if result:
            for sub in result:
                output.insert(tk.END, sub + "\n")
        else:
            output.insert(tk.END, "❌ No subdomains found")

    tk.Button(win, text="Find Subdomains", command=run_scan).pack(pady=10)
