import tkinter as tk

# IMPORT ALL TOOLS 
from tools.crypto.crypto_gui import open_crypto_tool
from tools.system.integrity_gui import open_integrity_tool
from tools.network.port_scanner_gui import open_port_scanner_tool
from tools.web.web_gui import open_web_tool
from tools.web.api_gui import open_api_tool
from tools.web.sql_gui import open_sql_tool
from tools.system.bruteforce_gui import open_bruteforce_tool
from tools.system.screenshot_gui import open_screenshot_tool
from tools.system.password_gui import open_password_tool
from tools.network.subdomain_gui import open_subdomain_tool
from tools.system.file_manager_gui import open_file_manager
from tools.web.header_gui import open_header_tool
from tools.network.dns_gui import open_dns_tool
from tools.system.password_generator_gui import open_password_generator
from tools.web.vuln_report_gui import open_vuln_report_tool
from tools.system.wordlist_gui import open_wordlist_tool

def launch_dashboard():
    root = tk.Tk()
    root.title("Advanced Cyber Security Toolkit")

    # FULL SCREEN 
    try:
        root.state("zoomed")
    except:
        root.geometry("1200x800")

    # COLORS
    BG_COLOR = "#0f172a"
    FG_COLOR = "white"
    BTN_COLOR = "#1e293b"
    PANEL_COLOR = "#020617"
    HEADER_FOOTER = "#020617"

    root.configure(bg=BG_COLOR)

    # HEADER 
    header = tk.Frame(root, bg=HEADER_FOOTER, height=60)
    header.pack(fill="x")

    tk.Label(
        header,
        text="⚡ ADVANCED CYBER SECURITY TOOLKIT ⚡",
        font=("Arial", 18, "bold"),
        fg="cyan",
        bg=HEADER_FOOTER
    ).pack(pady=(8, 0))

    tk.Label(
        header,
        text="Developed by Sunil Choudhary",
        font=("Arial", 10),
        fg="lightgray",
        bg=HEADER_FOOTER
    ).pack(pady=(0, 8))

    # MAIN FRAME
    main_container = tk.Frame(root, bg=BG_COLOR)
    main_container.pack(fill="both", expand=True, pady=20)

    frame = tk.Frame(main_container, bg=BG_COLOR)
    frame.pack()

    # ACTIVITY PANEL
    tk.Label(
        frame,
        text="Live Activity Panel",
        font=("Arial", 12, "bold"),
        fg="lightgreen",
        bg=BG_COLOR
    ).grid(row=8, column=0, columnspan=2, pady=(20, 5))

    activity_box = tk.Text(
        frame,
        height=8,
        width=80,
        bg=PANEL_COLOR,
        fg="lightgreen",
        insertbackground="white"
    )
    
    activity_box.grid(row=9, column=0, columnspan=2, pady=10)

    def log_activity(text):
        activity_box.insert(tk.END, text + "\n")
        activity_box.see(tk.END)

    # FUNCTIONS 
    def crypto():
        log_activity("🔐 Cryptography Tool Opened")
        open_crypto_tool()

    def integrity():
        log_activity("📁 File Integrity Tool Opened")
        open_integrity_tool()

    def port():
        log_activity("🌐 Port Scanner Opened")
        open_port_scanner_tool()

    def web():
        log_activity("🌍 Web Scanner Opened")
        open_web_tool()

    def api():
        log_activity("🔗 API Tester Opened")
        open_api_tool()

    def sql():
        log_activity("💉 SQL Tool Opened")
        open_sql_tool()

    def brute():
        log_activity("🔑 Brute Force Simulator Opened")
        open_bruteforce_tool()

    def screenshot():
        log_activity("📸 Screenshot Tool Opened")
        open_screenshot_tool()

    def password():
        log_activity("🛡 Password Checker Opened")
        open_password_tool()

    def subdomain():
        log_activity("🌐 Subdomain Finder Opened")
        open_subdomain_tool()

    def file_manager():
        log_activity("📂 File Automation Tool Opened")
        open_file_manager()

    def header_check():
        log_activity("🛡 Header Analyzer Opened")
        open_header_tool()

    def dns_lookup():
        log_activity("🌐 DNS Tool Opened")
        open_dns_tool()

    def password_gen():
        log_activity("🔐 Password Generator Opened")
        open_password_generator()

    def vuln_report():
        log_activity("🛡 Vulnerability Report Tool Opened")
        open_vuln_report_tool()

    def wordlist():
        log_activity("🧠 Wordlist Generator Opened")
        open_wordlist_tool()

    # BUTTON STYLE 
    def btn(text, cmd, r, c):
        tk.Button(
            frame,
            text=text,
            width=25,
            bg=BTN_COLOR,
            fg=FG_COLOR,
            activebackground="#22c55e",
            activeforeground="black",
            cursor="hand2",
            command=cmd
        ).grid(row=r, column=c, padx=10, pady=10)

    # BUTTONS 
    btn("Cryptography Tool", crypto, 0, 0)
    btn("File Integrity", integrity, 0, 1)

    btn("Port Scanner", port, 1, 0)
    btn("Web Scanner", web, 1, 1)

    btn("API Tester", api, 2, 0)
    btn("SQL Tool", sql, 2, 1)

    btn("Brute Force Simulator", brute, 3, 0)
    btn("Screenshot Tool", screenshot, 3, 1)

    btn("Password Checker", password, 4, 0)
    btn("Subdomain Finder", subdomain, 4, 1)

    btn("File Automation Tool", file_manager, 5, 0)
    btn("Header Analyzer", header_check, 5, 1)

    btn("DNS / WHOIS Tool", dns_lookup, 6, 0)
    btn("Password Generator", password_gen, 6, 1)

    btn("Vulnerability Report", vuln_report, 7, 0)
    btn("Wordlist Generator", wordlist, 7, 1)

    # FOOTER
    footer = tk.Frame(root, bg=HEADER_FOOTER, height=35)
    footer.pack(side="bottom", fill="x")

    tk.Label(
        footer,
        text="Ethical Use Only | Advanced Cyber Security Toolkit | Sunil Choudhary",
        font=("Arial", 9),
        fg="lightgray",
        bg=HEADER_FOOTER
    ).pack(pady=7)

    root.mainloop()
