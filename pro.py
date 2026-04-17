import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox

FILE_TYPES = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp'],
    'Documents': ['.pdf', '.docx', '.doc', '.txt', '.xlsx', '.pptx', '.md'],
    'Audio': ['.mp3', '.wav', '.aac', '.flac'],
    'Videos': ['.mp4', '.avi', '.mov', '.mkv'],
    'Archives': ['.zip', '.rar', '.tar', '.gz'],
    'Scripts': ['.js', '.sh', '.bat', '.py'],
}

move_history = []

def get_unique_name(dest_path):
    base, ext = os.path.splitext(dest_path)
    counter = 1
    new_path = dest_path

    while os.path.exists(new_path):
        new_path = f"{base}({counter}){ext}"
        counter += 1

    return new_path

def organize_files():
    folder_path = folder_selected.get()

    if not folder_path:
        messagebox.showerror("Error", "Please select a folder first!")
        return

    for folder in FILE_TYPES.keys():
        os.makedirs(os.path.join(folder_path, folder), exist_ok=True)

    global move_history
    move_history = []

    for file in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file)

        if os.path.isdir(file_path):
            continue

        file_ext = os.path.splitext(file)[1].lower()

        for folder, extensions in FILE_TYPES.items():
            if file_ext in extensions:
                dest_path = os.path.join(folder_path, folder, file)

                dest_path = get_unique_name(dest_path)

                shutil.move(file_path, dest_path)

                move_history.append((dest_path, file_path))
                break

    messagebox.showinfo("Success", "Files organized successfully!")

def undo_action():
    if not move_history:
        messagebox.showwarning("Undo", "Nothing to undo!")
        return

    for src, dest in reversed(move_history):
        if os.path.exists(src):
            shutil.move(src, dest)

    messagebox.showinfo("Undo", "Undo completed!")
    move_history.clear()


def browse_folder():
    path = filedialog.askdirectory()
    folder_selected.set(path)

root = tk.Tk()
root.title("Smart File Organizer")
root.geometry("400x250")

folder_selected = tk.StringVar()

tk.Label(root, text="Select Folder:", font=("Arial", 12)).pack(pady=10)

tk.Entry(root, textvariable=folder_selected, width=40).pack(pady=5)

tk.Button(root, text="Browse", command=browse_folder).pack(pady=5)

tk.Button(root, text="Organize Files", bg="green", fg="white", command=organize_files).pack(pady=10)

tk.Button(root, text="Undo", bg="orange", command=undo_action).pack(pady=5)

tk.Button(root, text="Exit", bg="red", fg="white", command=root.quit).pack(pady=10)

root.mainloop()