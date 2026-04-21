import tkinter as tk
from tools.system.file_manager import create_file, read_file, create_folder

def open_file_manager():
    win = tk.Toplevel()
    win.title("File Automation Tool")
    win.geometry("600x500")

    tk.Label(win, text="File / Folder Path:").pack()
    path_entry = tk.Entry(win, width=60)
    path_entry.pack(pady=5)

    tk.Label(win, text="Content (for file):").pack()
    content_box = tk.Text(win, height=6, width=60)
    content_box.pack(pady=5)

    output = tk.Text(win, height=10, width=60)
    output.pack(pady=10)

    def create_file_action():
        path = path_entry.get()
        content = content_box.get("1.0", tk.END)
        result = create_file(path, content)
        output.delete("1.0", tk.END)
        output.insert(tk.END, result)

    def read_file_action():
        path = path_entry.get()
        result = read_file(path)
        output.delete("1.0", tk.END)
        output.insert(tk.END, result)

    def create_folder_action():
        path = path_entry.get()
        result = create_folder(path)
        output.delete("1.0", tk.END)
        output.insert(tk.END, result)

    tk.Button(win, text="Create File", command=create_file_action).pack(pady=5)
    tk.Button(win, text="Read File", command=read_file_action).pack(pady=5)
    tk.Button(win, text="Create Folder", command=create_folder_action).pack(pady=5)
