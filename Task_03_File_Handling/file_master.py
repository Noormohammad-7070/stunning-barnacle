
import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter.scrolledtext import ScrolledText
from pathlib import Path

BG = "#0F172A"
CARD = "#1E293B"
WHITE = "#FFFFFF"
GRAY = "#94A3B8"
BLUE = "#38BDF8"
GREEN = "#4ADE80"


class FileMaster:

    def __init__(self, root):
        self.root = root
        self.root.title("FileMaster - Text File Manager")
        self.root.geometry("1000x750")
        self.root.minsize(800, 550)
        self.root.state("zoomed")
        self.root.configure(bg=BG)

        self.current_file = None
        self.saved_text = ""

        self.create_ui()
        self.root.protocol("WM_DELETE_WINDOW", self.close_app)

    def create_ui(self):

        tk.Label(
            self.root,
            text="FileMaster",
            font=("Segoe UI", 30, "bold"),
            bg=BG,
            fg=WHITE
        ).pack(pady=(10, 0))

        tk.Label(
            self.root,
            text="Read. Edit. Find. Replace. Save.",
            font=("Segoe UI", 12),
            bg=BG,
            fg=GRAY
        ).pack(pady=(0, 15))

        # File management toolbar
        toolbar = tk.Frame(self.root, bg=BG)
        toolbar.pack(fill="x", padx=25, pady=5)

        self.create_button(
            toolbar, "New File", self.new_file, "#475569"
        )

        self.create_button(
            toolbar, "Open File", self.open_file, "#2563EB"
        )

        self.create_button(
            toolbar, "Save File", self.save_file, "#16A34A"
        )

        self.create_button(
            toolbar, "Save As", self.save_as, "#0891B2"
        )

        self.create_button(
            toolbar, "Clear Text", self.clear_text, "#DC2626"
        )

        # Current file information
        self.file_label = tk.Label(
            self.root,
            text="Current File: Untitled",
            font=("Segoe UI", 11),
            bg=BG,
            fg=BLUE,
            anchor="w"
        )

        self.file_label.pack(fill="x", padx=30, pady=5)

        # Find and replace section
        search_frame = tk.Frame(
            self.root,
            bg=CARD,
            padx=15,
            pady=12
        )

        search_frame.pack(fill="x", padx=25, pady=5)

        tk.Label(
            search_frame,
            text="Find:",
            font=("Segoe UI", 11, "bold"),
            bg=CARD,
            fg=WHITE
        ).grid(row=0, column=0, padx=5)

        self.find_entry = tk.Entry(
            search_frame,
            font=("Segoe UI", 12),
            bg="#334155",
            fg=WHITE,
            insertbackground=WHITE,
            relief="flat"
        )

        self.find_entry.grid(
            row=0, column=1,
            sticky="ew", padx=5, ipady=7
        )

        tk.Label(
            search_frame,
            text="Replace:",
            font=("Segoe UI", 11, "bold"),
            bg=CARD,
            fg=WHITE
        ).grid(row=0, column=2, padx=5)

        self.replace_entry = tk.Entry(
            search_frame,
            font=("Segoe UI", 12),
            bg="#334155",
            fg=WHITE,
            insertbackground=WHITE,
            relief="flat"
        )

        self.replace_entry.grid(
            row=0, column=3,
            sticky="ew", padx=5, ipady=7
        )

        tk.Button(
            search_frame,
            text="Find All",
            command=self.find_text,
            bg="#2563EB",
            fg=WHITE,
            font=("Segoe UI", 11, "bold"),
            relief="flat",
            padx=12,
            pady=7
        ).grid(row=0, column=4, padx=5)

        tk.Button(
            search_frame,
            text="Replace All",
            command=self.replace_text,
            bg="#D97706",
            fg=WHITE,
            font=("Segoe UI", 11, "bold"),
            relief="flat",
            padx=12,
            pady=7
        ).grid(row=0, column=5, padx=5)

        search_frame.columnconfigure(1, weight=1)
        search_frame.columnconfigure(3, weight=1)

        # Footer
        tk.Label(
            self.root,
            text="Python Development Internship | Noor Mohammad",
            font=("Segoe UI", 10),
            bg=BG,
            fg=GRAY
        ).pack(side="bottom", pady=8)

        # Status bar
        status_frame = tk.Frame(self.root, bg=CARD)
        status_frame.pack(
            side="bottom",
            fill="x",
            padx=25,
            pady=5
        )

        self.status_label = tk.Label(
            status_frame,
            text="Ready",
            font=("Segoe UI", 11),
            bg=CARD,
            fg=GREEN
        )

        self.status_label.pack(side="left", padx=10, pady=8)

        self.count_label = tk.Label(
            status_frame,
            text="Words: 0 | Characters: 0",
            font=("Segoe UI", 11),
            bg=CARD,
            fg=WHITE
        )

        self.count_label.pack(side="right", padx=10)

        # Text editor
        self.editor = ScrolledText(
            self.root,
            font=("Consolas", 13),
            bg=CARD,
            fg=WHITE,
            insertbackground=WHITE,
            selectbackground="#2563EB",
            relief="flat",
            wrap="word",
            undo=True,
            padx=15,
            pady=15
        )

        self.editor.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=10
        )

        self.editor.tag_configure(
            "highlight",
            background="#FBBF24",
            foreground="#000000"
        )

        self.editor.bind(
            "<<Modified>>",
            self.on_modified
        )

        # Keyboard shortcuts
        self.root.bind(
            "<Control-s>",
            lambda event: self.save_file()
        )

        self.root.bind(
            "<Control-o>",
            lambda event: self.open_file()
        )

        self.root.bind(
            "<Control-n>",
            lambda event: self.new_file()
        )

    def create_button(self, parent, text, command, color):

        tk.Button(
            parent,
            text=text,
            command=command,
            bg=color,
            fg=WHITE,
            font=("Segoe UI", 11, "bold"),
            relief="flat",
            cursor="hand2",
            padx=18,
            pady=9
        ).pack(side="left", padx=5)

    def get_text(self):
        return self.editor.get("1.0", "end-1c")

    def confirm_changes(self):

        if self.get_text() == self.saved_text:
            return True

        answer = messagebox.askyesnocancel(
            "Unsaved Changes",
            "Do you want to save your changes?"
        )

        if answer is None:
            return False

        if answer:
            return self.save_file()

        return True

    def new_file(self):

        if not self.confirm_changes():
            return

        self.editor.delete("1.0", tk.END)
        self.current_file = None
        self.saved_text = ""

        self.file_label.config(
            text="Current File: Untitled"
        )

        self.status_label.config(
            text="New file created"
        )

        self.update_counts()

    def open_file(self):

        if not self.confirm_changes():
            return

        file_path = filedialog.askopenfilename(
            title="Open Text File",
            filetypes=[
                ("Text Files", "*.txt"),
                ("All Files", "*.*")
            ]
        )

        if not file_path:
            return

        try:
            content = Path(file_path).read_text(
                encoding="utf-8-sig"
            )

            self.editor.delete("1.0", tk.END)
            self.editor.insert("1.0", content)

            self.current_file = Path(file_path)
            self.saved_text = content

            self.file_label.config(
                text=f"Current File: {self.current_file.name}"
            )

            self.status_label.config(
                text="File opened successfully"
            )

            self.update_counts()

        except (OSError, UnicodeError) as error:

            messagebox.showerror(
                "File Error",
                f"Unable to open the file:\n{error}"
            )

    def save_file(self):

        if self.current_file is None:
            return self.save_as()

        return self.write_file(self.current_file)

    def save_as(self):

        file_path = filedialog.asksaveasfilename(
            title="Save Text File",
            defaultextension=".txt",
            filetypes=[
                ("Text Files", "*.txt"),
                ("All Files", "*.*")
            ]
        )

        if not file_path:
            return False

        return self.write_file(Path(file_path))

    def write_file(self, file_path):

        try:
            content = self.get_text()

            file_path.write_text(
                content,
                encoding="utf-8"
            )

            self.current_file = file_path
            self.saved_text = content

            self.file_label.config(
                text=f"Current File: {file_path.name}"
            )

            self.status_label.config(
                text="File saved successfully"
            )

            messagebox.showinfo(
                "Success",
                "Your file has been saved successfully!"
            )

            return True

        except (OSError, UnicodeError) as error:

            messagebox.showerror(
                "Save Error",
                f"Unable to save the file:\n{error}"
            )

            return False

    def find_text(self):

        word = self.find_entry.get()

        self.editor.tag_remove(
            "highlight", "1.0", tk.END
        )

        if not word:
            messagebox.showwarning(
                "Input Required",
                "Enter a word or text to find."
            )
            return

        start = "1.0"
        count = 0
        match_length = tk.IntVar()

        while True:

            position = self.editor.search(
                word,
                start,
                stopindex="end-1c",
                exact=True,
                count=match_length
            )

            if not position:
                break

            end_position = (
                f"{position}+{match_length.get()}c"
            )

            self.editor.tag_add(
                "highlight",
                position,
                end_position
            )

            start = end_position
            count += 1

        self.status_label.config(
            text=f"Found {count} occurrence(s)"
        )

        if count == 0:
            messagebox.showinfo(
                "Search Result",
                "The specified text was not found."
            )

    def replace_text(self):

        old_word = self.find_entry.get()
        new_word = self.replace_entry.get()

        if not old_word:

            messagebox.showwarning(
                "Input Required",
                "Enter the text you want to replace."
            )

            return

        content = self.get_text()
        count = content.count(old_word)

        if count == 0:

            messagebox.showinfo(
                "Not Found",
                "The specified text was not found."
            )

            return

        modified_content = content.replace(
            old_word,
            new_word
        )

        self.editor.delete("1.0", tk.END)

        self.editor.insert(
            "1.0",
            modified_content
        )

        self.status_label.config(
            text=f"Replaced {count} occurrence(s)"
        )

        self.update_counts()

        messagebox.showinfo(
            "Replacement Successful",
            f"{count} occurrence(s) replaced successfully."
        )

    def clear_text(self):

        confirm = messagebox.askyesno(
            "Clear Text",
            "Do you want to clear all text?"
        )

        if confirm:
            self.editor.delete("1.0", tk.END)

            self.status_label.config(
                text="Text cleared"
            )

            self.update_counts()

    def on_modified(self, event=None):

        if self.editor.edit_modified():
            self.update_counts()
            self.editor.edit_modified(False)

    def update_counts(self):

        content = self.get_text()

        words = len(content.split())
        characters = len(content)

        self.count_label.config(
            text=f"Words: {words} | Characters: {characters}"
        )

    def close_app(self):

        if self.confirm_changes():
            self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = FileMaster(root)
    root.mainloop()
