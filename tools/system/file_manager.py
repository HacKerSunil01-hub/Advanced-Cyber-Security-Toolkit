import os

# 📄 Create File (Default → reports folder)
def create_file(file_path, content=""):
    try:
        # Agar koi bhi user sirf file name de tab  → reports me save
        if "/" not in file_path:
            file_path = "reports/" + file_path

        # Folder automatically create ho jayega
        os.makedirs(os.path.dirname(file_path), exist_ok=True)

        with open(file_path, "w") as f:
            f.write(content)

        return f"✅ File created: {file_path}"

    except Exception as e:
        return f"❌ Error creating file: {e}"


# 📖 Read File
def read_file(file_path):
    try:
        # Agar koi user sirf file name de tab → reports me read karega
        if "/" not in file_path:
            file_path = "reports/" + file_path

        with open(file_path, "r") as f:
            return f.read()

    except Exception as e:
        return f"❌ Error reading file: {e}"


# 📁 Create Folder (Default → reports folder)
def create_folder(folder_path):
    try:
        # Agar simple folder name dega → reports me create hogi
        if "/" not in folder_path:
            folder_path = "reports/" + folder_path

        os.makedirs(folder_path, exist_ok=True)

        return f"✅ Folder created: {folder_path}"

    except Exception as e:
        return f"❌ Error creating folder: {e}"
