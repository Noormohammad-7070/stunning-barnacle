
import tkinter as tk
from tkinter import ttk, messagebox
import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("tasks.json")

class TodoApp:

    def __init__(self, root):
        self.root = root
        self.root.title("TaskFlow - To-Do List")
        self.root.geometry("950x750")
        self.root.minsize(800, 650)
        self.root.state("zoomed")
        self.root.configure(bg="#0F172A")

        self.tasks = self.load_tasks()
        self.create_ui()
        self.refresh_tasks()

    def load_tasks(self):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as file:
                return json.load(file)

        except FileNotFoundError:
            return []

        except (OSError, json.JSONDecodeError):
            messagebox.showwarning(
                "Storage Error",
                "Unable to read saved tasks."
            )
            return []

    def save_tasks(self):
        try:
            with open(DATA_FILE, "w", encoding="utf-8") as file:
                json.dump(self.tasks, file, indent=4)

        except OSError as error:
            messagebox.showerror("Storage Error", str(error))

    def create_ui(self):

        # Main heading
        tk.Label(
            self.root,
            text="TaskFlow",
            font=("Segoe UI", 30, "bold"),
            bg="#0F172A",
            fg="#FFFFFF"
        ).pack(pady=(15, 0))

        tk.Label(
            self.root,
            text="Organize your day. Achieve your goals.",
            font=("Segoe UI", 12),
            bg="#0F172A",
            fg="#94A3B8"
        ).pack(pady=(0, 15))

        # Dashboard statistics
        stats = tk.Frame(self.root, bg="#0F172A")
        stats.pack(fill="x", padx=30, pady=5)

        self.total_label = self.create_card(
            stats, "Total Tasks", "#38BDF8"
        )

        self.completed_label = self.create_card(
            stats, "Completed", "#22C55E"
        )

        self.pending_label = self.create_card(
            stats, "Pending", "#F59E0B"
        )

        # Task input section
        input_frame = tk.Frame(self.root, bg="#0F172A")
        input_frame.pack(fill="x", padx=30, pady=15)

        self.task_entry = tk.Entry(
            input_frame,
            font=("Segoe UI", 14),
            bg="#1E293B",
            fg="white",
            insertbackground="white",
            relief="flat"
        )

        self.task_entry.pack(
            side="left",
            fill="x",
            expand=True,
            ipady=10
        )

        self.task_entry.bind(
            "<Return>", lambda event: self.add_task()
        )

        tk.Button(
            input_frame,
            text="+ Add Task",
            command=self.add_task,
            bg="#2563EB",
            fg="white",
            activebackground="#1D4ED8",
            activeforeground="white",
            font=("Segoe UI", 11, "bold"),
            relief="flat",
            cursor="hand2",
            padx=20,
            pady=9
        ).pack(side="right", padx=(10, 0))

        # Footer
        tk.Label(
            self.root,
            text="Python Development Internship | Noor Mohammad",
            bg="#0F172A",
            fg="#94A3B8",
            font=("Segoe UI", 10)
        ).pack(side="bottom", pady=10)

        # Action buttons
        buttons = tk.Frame(self.root, bg="#0F172A")
        buttons.pack(side="bottom", pady=10)

        self.create_button(
            buttons,
            "Mark Completed",
            self.complete_task,
            "#16A34A"
        )

        self.create_button(
            buttons,
            "Mark Pending",
            self.pending_task,
            "#D97706"
        )

        self.create_button(
            buttons,
            "Delete Task",
            self.delete_task,
            "#DC2626"
        )

        # Table styling
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background="#1E293B",
            foreground="white",
            fieldbackground="#1E293B",
            rowheight=35,
            font=("Segoe UI", 11),
            borderwidth=0
        )

        style.configure(
            "Treeview.Heading",
            background="#334155",
            foreground="white",
            font=("Segoe UI", 11, "bold")
        )

        style.map(
            "Treeview",
            background=[("selected", "#2563EB")],
            foreground=[("selected", "white")]
        )

        # Table container
        table_frame = tk.Frame(
            self.root,
            bg="#0F172A"
        )

        table_frame.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=10
        )

        # Task table
        self.tree = ttk.Treeview(
            table_frame,
            columns=("task", "status"),
            show="headings",
            selectmode="browse",
            height=5
        )

        self.tree.heading(
            "task", text="Task Description"
        )

        self.tree.heading(
            "status", text="Status"
        )

        self.tree.column(
            "task", width=500, minwidth=200
        )

        self.tree.column(
            "status",
            width=150,
            minwidth=100,
            anchor="center",
            stretch=False
        )

        # Vertical scrollbar
        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.tree.yview
        )

        self.tree.configure(
            yscrollcommand=scrollbar.set
        )

        scrollbar.pack(side="right", fill="y")

        self.tree.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.tree.tag_configure(
            "completed", foreground="#4ADE80"
        )

        self.tree.tag_configure(
            "pending", foreground="#FBBF24"
        )

        self.task_entry.focus_set()

    def create_card(self, parent, title, color):

        card = tk.Frame(parent, bg="#1E293B")

        card.pack(
            side="left",
            fill="both",
            expand=True,
            padx=5,
            ipady=8
        )

        tk.Label(
            card,
            text=title,
            bg="#1E293B",
            fg="#CBD5E1",
            font=("Segoe UI", 11)
        ).pack()

        label = tk.Label(
            card,
            text="0",
            bg="#1E293B",
            fg=color,
            font=("Segoe UI", 26, "bold")
        )

        label.pack()

        return label

    def create_button(self, parent, text, command, color):

        tk.Button(
            parent,
            text=text,
            command=command,
            bg=color,
            fg="white",
            activebackground=color,
            activeforeground="white",
            font=("Segoe UI", 11, "bold"),
            relief="flat",
            cursor="hand2",
            padx=15,
            pady=10
        ).pack(side="left", padx=5)

    def add_task(self):

        description = self.task_entry.get().strip()

        if not description:
            messagebox.showwarning(
                "Empty Task",
                "Please enter a task."
            )
            return

        self.tasks.append({
            "description": description,
            "completed": False
        })

        self.task_entry.delete(0, tk.END)

        self.save_tasks()
        self.refresh_tasks()
        self.task_entry.focus_set()

    def selected_index(self):

        selected = self.tree.selection()

        if not selected:
            messagebox.showwarning(
                "Selection Required",
                "Please select a task."
            )
            return None

        return int(selected[0])

    def complete_task(self):

        index = self.selected_index()

        if index is not None:
            self.tasks[index]["completed"] = True

            self.save_tasks()
            self.refresh_tasks()

    def pending_task(self):

        index = self.selected_index()

        if index is not None:
            self.tasks[index]["completed"] = False

            self.save_tasks()
            self.refresh_tasks()

    def delete_task(self):

        index = self.selected_index()

        if index is not None:

            confirm = messagebox.askyesno(
                "Delete Task",
                "Are you sure you want to delete this task?"
            )

            if confirm:
                self.tasks.pop(index)

                self.save_tasks()
                self.refresh_tasks()

    def refresh_tasks(self):

        for item in self.tree.get_children():
            self.tree.delete(item)

        for index, task in enumerate(self.tasks):

            status = (
                "Completed"
                if task["completed"]
                else "Pending"
            )

            tag = (
                "completed"
                if task["completed"]
                else "pending"
            )

            self.tree.insert(
                "",
                "end",
                iid=str(index),
                values=(task["description"], status),
                tags=(tag,)
            )

        total = len(self.tasks)

        completed = sum(
            task["completed"] for task in self.tasks
        )

        pending = total - completed

        self.total_label.config(text=str(total))
        self.completed_label.config(text=str(completed))
        self.pending_label.config(text=str(pending))

if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()