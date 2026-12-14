
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from tkinter.scrolledtext import ScrolledText
from collections import Counter
from pathlib import Path
import re

BG = "#0F172A"
CARD = "#1E293B"
WHITE = "#FFFFFF"
GRAY = "#94A3B8"
BLUE = "#38BDF8"
GREEN = "#4ADE80"


class WordMaster:

    def __init__(self, root):

        self.root = root
        self.root.title("WordMaster - Word Count Tool")
        self.root.geometry("1100x800")
        self.root.minsize(800, 600)
        self.root.state("zoomed")
        self.root.configure(bg=BG)

        self.stats = {}
        self.word_frequency = Counter()

        self.create_ui()
        self.analyze_text()

    def create_ui(self):

        # Application heading
        tk.Label(
            self.root,
            text="WordMaster",
            font=("Segoe UI", 30, "bold"),
            bg=BG,
            fg=WHITE
        ).pack(pady=(10, 0))

        tk.Label(
            self.root,
            text="Write. Count. Analyze.",
            font=("Segoe UI", 12),
            bg=BG,
            fg=GRAY
        ).pack(pady=(0, 10))

        # Statistics dashboard
        stats_frame = tk.Frame(self.root, bg=BG)

        stats_frame.pack(
            fill="x",
            padx=25,
            pady=5
        )

        cards = [
            ("Total Words", BLUE),
            ("Characters", GREEN),
            ("Total Lines", "#FBBF24"),
            ("Without Spaces", "#C084FC"),
            ("Sentences", "#FB923C"),
            ("Unique Words", "#2DD4BF")
        ]

        for index, (name, color) in enumerate(cards):

            card = tk.Frame(
                stats_frame,
                bg=CARD,
                padx=10,
                pady=8
            )

            card.grid(
                row=index // 3,
                column=index % 3,
                sticky="nsew",
                padx=5,
                pady=5
            )

            stats_frame.columnconfigure(
                index % 3,
                weight=1
            )

            value_label = tk.Label(
                card,
                text="0",
                font=("Segoe UI", 24, "bold"),
                bg=CARD,
                fg=color
            )

            value_label.pack()

            tk.Label(
                card,
                text=name,
                font=("Segoe UI", 11),
                bg=CARD,
                fg=WHITE
            ).pack()

            self.stats[name] = value_label

        # Action buttons
        toolbar = tk.Frame(self.root, bg=BG)

        toolbar.pack(
            fill="x",
            padx=25,
            pady=8
        )

        self.create_button(
            toolbar,
            "Open File",
            self.open_file,
            "#2563EB"
        )

        self.create_button(
            toolbar,
            "Analyze Text",
            self.analyze_text,
            "#0891B2"
        )

        self.create_button(
            toolbar,
            "Export Report",
            self.export_report,
            "#16A34A"
        )

        self.create_button(
            toolbar,
            "Clear Text",
            self.clear_text,
            "#DC2626"
        )

        # Footer
        tk.Label(
            self.root,
            text="Python Development Internship | Noor Mohammad",
            font=("Segoe UI", 10),
            bg=BG,
            fg=GRAY
        ).pack(side="bottom", pady=8)

        # Status bar
        self.status_label = tk.Label(
            self.root,
            text="Ready to analyze",
            font=("Segoe UI", 11),
            bg=CARD,
            fg=GREEN,
            anchor="w",
            padx=10,
            pady=7
        )

        self.status_label.pack(
            side="bottom",
            fill="x",
            padx=25,
            pady=5
        )

        # Main content area
        content_frame = tk.Frame(
            self.root,
            bg=BG
        )

        content_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=5
        )

        content_frame.columnconfigure(0, weight=3)
        content_frame.columnconfigure(1, weight=2)
        content_frame.rowconfigure(0, weight=1)

        # Text editor section
        editor_frame = tk.Frame(
            content_frame,
            bg=BG
        )

        editor_frame.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=(0, 8)
        )

        tk.Label(
            editor_frame,
            text="Text Editor",
            font=("Segoe UI", 15, "bold"),
            bg=BG,
            fg=WHITE
        ).pack(anchor="w", pady=5)

        self.editor = ScrolledText(
            editor_frame,
            font=("Consolas", 13),
            bg=CARD,
            fg=WHITE,
            insertbackground=WHITE,
            relief="flat",
            wrap="word",
            undo=True,
            padx=15,
            pady=15
        )

        self.editor.pack(
            fill="both",
            expand=True
        )

        self.editor.bind(
            "<<Modified>>",
            self.on_modified
        )

        # Word frequency section
        frequency_frame = tk.Frame(
            content_frame,
            bg=BG
        )

        frequency_frame.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=(8, 0)
        )

        tk.Label(
            frequency_frame,
            text="Word Frequency Analysis",
            font=("Segoe UI", 15, "bold"),
            bg=BG,
            fg=WHITE
        ).pack(anchor="w", pady=5)

        # Table styling
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background=CARD,
            foreground=WHITE,
            fieldbackground=CARD,
            rowheight=30,
            font=("Segoe UI", 11)
        )

        style.configure(
            "Treeview.Heading",
            background="#334155",
            foreground=WHITE,
            font=("Segoe UI", 11, "bold")
        )

        style.map(
            "Treeview",
            background=[("selected", "#2563EB")]
        )

        table_frame = tk.Frame(
            frequency_frame,
            bg=CARD
        )

        table_frame.pack(
            fill="both",
            expand=True
        )

        self.frequency_table = ttk.Treeview(
            table_frame,
            columns=("word", "frequency"),
            show="headings"
        )

        self.frequency_table.heading(
            "word",
            text="Word"
        )

        self.frequency_table.heading(
            "frequency",
            text="Frequency"
        )

        self.frequency_table.column(
            "word",
            width=160,
            anchor="w"
        )

        self.frequency_table.column(
            "frequency",
            width=100,
            anchor="center"
        )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.frequency_table.yview
        )

        self.frequency_table.configure(
            yscrollcommand=scrollbar.set
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        self.frequency_table.pack(
            side="left",
            fill="both",
            expand=True
        )

    def create_button(
        self, parent, text, command, color
    ):

        tk.Button(
            parent,
            text=text,
            command=command,
            bg=color,
            fg=WHITE,
            font=("Segoe UI", 11, "bold"),
            relief="flat",
            cursor="hand2",
            padx=20,
            pady=8
        ).pack(side="left", padx=5)

    def get_text(self):

        return self.editor.get(
            "1.0", "end-1c"
        )

    def calculate_statistics(self, text):

        words = re.findall(
            r"\b\w+(?:['’-]\w+)*\b",
            text.lower()
        )

        total_words = len(words)

        total_characters = len(text)

        without_spaces = sum(
            1 for character in text
            if not character.isspace()
        )

        total_lines = (
            len(text.split("\n")) if text else 0
        )

        sentences = len([
            sentence
            for sentence in re.split(r"[.!?]+", text)
            if sentence.strip()
        ])

        unique_words = len(set(words))

        self.word_frequency = Counter(words)

        return {
            "Total Words": total_words,
            "Characters": total_characters,
            "Total Lines": total_lines,
            "Without Spaces": without_spaces,
            "Sentences": sentences,
            "Unique Words": unique_words
        }

    def analyze_text(self):

        text = self.get_text()

        statistics = self.calculate_statistics(text)

        # Update dashboard
        for name, value in statistics.items():

            self.stats[name].config(
                text=f"{value:,}"
            )

        # Clear previous frequency results
        for item in self.frequency_table.get_children():

            self.frequency_table.delete(item)

        # Display word frequency
        for word, frequency in (
            self.word_frequency.most_common()
        ):

            self.frequency_table.insert(
                "",
                "end",
                values=(word, frequency)
            )

        self.status_label.config(
            text=(
                "Text analyzed successfully"
                if text.strip()
                else "Enter text or open a text file"
            ),
            fg=GREEN
        )

    def on_modified(self, event=None):

        if self.editor.edit_modified():

            self.editor.edit_modified(False)

            self.analyze_text()

    def open_file(self):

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

            self.analyze_text()

            self.status_label.config(
                text=f"File opened: {Path(file_path).name}"
            )

        except (OSError, UnicodeError) as error:

            messagebox.showerror(
                "File Error",
                f"Unable to open file:\n{error}"
            )

    def export_report(self):

        text = self.get_text()

        if not text.strip():

            messagebox.showwarning(
                "No Text",
                "Enter some text before exporting."
            )

            return

        statistics = self.calculate_statistics(text)

        report = [
            "WORDMASTER - TEXT ANALYSIS REPORT",
            "=" * 50,
            "",
            "TEXT STATISTICS",
            "-" * 50
        ]

        for name, value in statistics.items():

            report.append(f"{name}: {value}")

        report.extend([
            "",
            "WORD FREQUENCY ANALYSIS",
            "-" * 50
        ])

        for word, frequency in (
            self.word_frequency.most_common()
        ):

            report.append(f"{word}: {frequency}")

        report.extend([
            "",
            "ORIGINAL TEXT",
            "-" * 50,
            text,
            "",
            "=" * 50,
            "Developed by Noor Mohammad",
            "Python Development Internship"
        ])

        file_path = filedialog.asksaveasfilename(
            title="Export Analysis Report",
            defaultextension=".txt",
            initialfile="word_analysis_report.txt",
            filetypes=[
                ("Text Files", "*.txt")
            ]
        )

        if not file_path:
            return

        try:

            Path(file_path).write_text(
                "\n".join(report),
                encoding="utf-8"
            )

            self.status_label.config(
                text="Report exported successfully"
            )

            messagebox.showinfo(
                "Success",
                "Word analysis report saved successfully!"
            )

        except (OSError, UnicodeError) as error:

            messagebox.showerror(
                "Export Error",
                str(error)
            )

    def clear_text(self):

        self.editor.delete("1.0", tk.END)

        self.analyze_text()

        self.status_label.config(
            text="Text cleared successfully"
        )


if __name__ == "__main__":

    root = tk.Tk()
    app = WordMaster(root)
    root.mainloop()
