import tkinter as tk
from tkinterdnd2 import DND_FILES, TkinterDnD
import os
import ntpath

class DragDropApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Audio Converter")
        self.root.geometry("650x520")

        self.file_paths = []

        # Project name input
        tk.Label(root, text="Project Name:").pack()
        self.project_name_var = tk.StringVar()
        self.project_entry = tk.Entry(root, textvariable=self.project_name_var, width=40)
        self.project_entry.pack(pady=5)

        # Drop label
        self.drop_label = tk.Label(root, text="Drag and drop audio files here", width=70, height=10, bg="lightgray")
        self.drop_label.pack(pady=15)
        self.drop_label.drop_target_register(DND_FILES)
        self.drop_label.dnd_bind('<<Drop>>', self.on_drop)

        # Listbox
        self.file_listbox = tk.Listbox(root, width=80, height=10)
        self.file_listbox.pack(pady=10)

        # Start and Clear buttons
        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=10)

        self.start_button = tk.Button(btn_frame, text="Start Conversion", command=self.start_processing)
        self.start_button.pack(side=tk.LEFT, padx=10)

        self.clear_button = tk.Button(btn_frame, text="Clear List", command=self.clear_list)
        self.clear_button.pack(side=tk.LEFT, padx=10)

    def on_drop(self, event):
        files = self.root.tk.splitlist(event.data)
        for file_path in files:
            full_path = os.path.abspath(file_path)
            if full_path not in self.file_paths:
                self.file_paths.append(full_path)
                self.file_listbox.insert(tk.END, full_path)

    def start_processing(self):
        project_name = self.project_name_var.get().strip()
        if not project_name:
            print("❌ Please enter a project name.")
            return

        output_dir = os.path.join("I:/mp3Converted", project_name)
        os.makedirs(output_dir, exist_ok=True)

        for file_path in self.file_paths:
            self.process_file(file_path, output_dir)

    def clear_list(self):
        self.file_paths.clear()
        self.file_listbox.delete(0, tk.END)
        print("🧹 Cleared file list.")

    def process_file(self, file_path, output_dir):
        ext = os.path.splitext(file_path)[1].lower()
        if ext not in ('.wav', '.flac'):
            print(f"⚠️ Skipping unsupported file: {file_path}")
            return

        base_name = ntpath.basename(file_path)
        name_without_ext = os.path.splitext(base_name)[0]
        name_cleaned = name_without_ext.replace(" ", "-")
        output_filename = f"{name_cleaned}.mp3"
        output_path = os.path.join(output_dir, output_filename)

        command = f'ffmpeg -y -i "{file_path}" -ar 44100 -ac 2 -b:a 192k "{output_path}"'
        result = os.system(command)

        if result == 0:
            print(f"✅ Converted: {file_path} → {output_path}")
        else:
            print(f"❌ Failed to convert: {file_path}")

if __name__ == "__main__":
    root = TkinterDnD.Tk()
    app = DragDropApp(root)
    root.mainloop()
