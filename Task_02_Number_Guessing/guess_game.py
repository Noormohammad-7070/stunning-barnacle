
import tkinter as tk
from tkinter import ttk, messagebox
import random

# Set to False before final internship submission
DEBUG_MODE = False

BG = "#0F172A"
CARD = "#1E293B"
INPUT = "#334155"
WHITE = "#FFFFFF"
BLUE = "#38BDF8"
GREEN = "#4ADE80"
YELLOW = "#FBBF24"
GRAY = "#94A3B8"


class GuessMaster:

    def __init__(self, root):
        self.root = root
        self.root.title("GuessMaster - Number Guessing Game")
        self.root.geometry("900x750")
        self.root.minsize(650, 550)
        self.root.state("zoomed")
        self.root.configure(bg=BG)

        self.levels = {
            "Easy": 50,
            "Medium": 100,
            "Hard": 500
        }

        self.difficulty = tk.StringVar(value="Easy")
        self.secret_number = 0
        self.attempts = 0
        self.game_over = False

        self.create_ui()
        self.new_game()

    def create_ui(self):

        # Application heading
        tk.Label(
            self.root,
            text="GuessMaster",
            font=("Segoe UI", 30, "bold"),
            bg=BG,
            fg=WHITE
        ).pack(pady=(10, 0))

        tk.Label(
            self.root,
            text="Think. Guess. Challenge Yourself.",
            font=("Segoe UI", 12),
            bg=BG,
            fg=GRAY
        ).pack(pady=(0, 10))

        # Footer
        tk.Label(
            self.root,
            text="Python Development Internship | Noor Mohammad",
            font=("Segoe UI", 10),
            bg=BG,
            fg=GRAY
        ).pack(side="bottom", pady=8)

        # Main container
        container = tk.Frame(
            self.root,
            bg=CARD,
            padx=25,
            pady=12
        )

        container.pack(
            fill="both",
            expand=True,
            padx=35,
            pady=5
        )

        # Difficulty selection
        tk.Label(
            container,
            text="Select Difficulty",
            font=("Segoe UI", 12, "bold"),
            bg=CARD,
            fg=WHITE
        ).pack(pady=3)

        difficulty_box = ttk.Combobox(
            container,
            textvariable=self.difficulty,
            values=["Easy", "Medium", "Hard"],
            state="readonly",
            font=("Segoe UI", 12),
            width=20
        )

        difficulty_box.pack(pady=5)

        difficulty_box.bind(
            "<<ComboboxSelected>>",
            lambda event: self.new_game()
        )

        # Number range
        self.range_label = tk.Label(
            container,
            text="",
            font=("Segoe UI", 16, "bold"),
            bg=CARD,
            fg=BLUE
        )

        self.range_label.pack(pady=5)

        # Possible number range
        self.possible_label = tk.Label(
            container,
            text="",
            font=("Segoe UI", 13, "bold"),
            bg=CARD,
            fg=GREEN
        )

        self.possible_label.pack(pady=5)

        # Attempt counter
        self.attempt_label = tk.Label(
            container,
            text="Attempts: 0",
            font=("Segoe UI", 20, "bold"),
            bg=CARD,
            fg=YELLOW
        )

        self.attempt_label.pack(pady=5)

        # Number input
        self.guess_entry = tk.Entry(
            container,
            font=("Segoe UI", 22, "bold"),
            justify="center",
            bg=INPUT,
            fg=WHITE,
            insertbackground=WHITE,
            relief="flat",
            width=15
        )

        self.guess_entry.pack(ipady=6, pady=8)

        self.guess_entry.bind(
            "<Return>",
            lambda event: self.check_guess()
        )

        # Buttons
        button_frame = tk.Frame(container, bg=CARD)
        button_frame.pack(pady=5)

        self.guess_button = tk.Button(
            button_frame,
            text="Submit Guess",
            command=self.check_guess,
            font=("Segoe UI", 12, "bold"),
            bg="#2563EB",
            fg=WHITE,
            relief="flat",
            cursor="hand2",
            padx=20,
            pady=8
        )

        self.guess_button.pack(side="left", padx=5)

        tk.Button(
            button_frame,
            text="New Game",
            command=self.new_game,
            font=("Segoe UI", 12, "bold"),
            bg="#16A34A",
            fg=WHITE,
            relief="flat",
            cursor="hand2",
            padx=20,
            pady=8
        ).pack(side="left", padx=5)

        # Feedback message
        self.feedback_label = tk.Label(
            container,
            text="Enter your first guess!",
            font=("Segoe UI", 15, "bold"),
            bg=CARD,
            fg=WHITE,
            wraplength=600
        )

        self.feedback_label.pack(pady=8)

        # Guess history heading
        tk.Label(
            container,
            text="Guess History",
            font=("Segoe UI", 12, "bold"),
            bg=CARD,
            fg=WHITE
        ).pack(pady=5)

        # History container
        history_frame = tk.Frame(container, bg=INPUT)

        history_frame.pack(
            fill="both",
            expand=True,
            pady=5
        )

        self.history = tk.Listbox(
            history_frame,
            font=("Segoe UI", 11),
            bg=INPUT,
            fg=WHITE,
            relief="flat",
            height=3,
            highlightthickness=0
        )

        scrollbar = ttk.Scrollbar(
            history_frame,
            orient="vertical",
            command=self.history.yview
        )

        self.history.configure(
            yscrollcommand=scrollbar.set
        )

        scrollbar.pack(side="right", fill="y")

        self.history.pack(
            side="left",
            fill="both",
            expand=True
        )

    def new_game(self):

        self.maximum = self.levels[self.difficulty.get()]

        self.secret_number = random.randint(1, self.maximum)

        # Temporary debugging for testing
        if DEBUG_MODE:
            print("Secret Number:", self.secret_number, flush=True)

        self.attempts = 0
        self.game_over = False

        self.lowest = 1
        self.highest = self.maximum

        self.range_label.config(
            text=f"Guess a number between 1 and {self.maximum}"
        )

        self.possible_label.config(
            text=f"Possible Number Range: {self.lowest} - {self.highest}"
        )

        self.attempt_label.config(
            text="Attempts: 0"
        )

        self.feedback_label.config(
            text="Enter your first guess!",
            fg=WHITE
        )

        self.guess_entry.config(state="normal")
        self.guess_button.config(state="normal")

        self.guess_entry.delete(0, tk.END)
        self.history.delete(0, tk.END)

        self.guess_entry.focus_set()

    def check_guess(self):

        if self.game_over:
            return

        try:
            guess = int(self.guess_entry.get().strip())

        except ValueError:
            messagebox.showwarning(
                "Invalid Input",
                "Please enter a valid whole number."
            )
            return

        if not 1 <= guess <= self.maximum:

            messagebox.showwarning(
                "Out of Range",
                f"Enter a number between 1 and {self.maximum}."
            )
            return

        self.attempts += 1

        self.attempt_label.config(
            text=f"Attempts: {self.attempts}"
        )

        if guess < self.secret_number:

            self.lowest = max(self.lowest, guess + 1)

            feedback = "Too Low! Try a higher number."

            self.feedback_label.config(
                text=feedback,
                fg=BLUE
            )

        elif guess > self.secret_number:

            self.highest = min(self.highest, guess - 1)

            feedback = "Too High! Try a lower number."

            self.feedback_label.config(
                text=feedback,
                fg=YELLOW
            )

        else:

            feedback = "Correct! You won!"

            self.lowest = guess
            self.highest = guess

            self.game_over = True

            self.feedback_label.config(
                text=f"Congratulations! You won in {self.attempts} attempts.",
                fg=GREEN
            )

            self.guess_button.config(state="disabled")

        self.possible_label.config(
            text=f"Possible Number Range: {self.lowest} - {self.highest}"
        )

        self.history.insert(
            0,
            f"Attempt {self.attempts}: {guess} - {feedback}"
        )

        self.guess_entry.delete(0, tk.END)

        if self.game_over:

            self.guess_entry.config(state="disabled")

            messagebox.showinfo(
                "Congratulations!",
                f"The correct number was {self.secret_number}.\n\n"
                f"Total attempts: {self.attempts}\n\n"
                "You successfully completed the game!"
            )

        else:

            self.guess_entry.focus_set()


if __name__ == "__main__":
    root = tk.Tk()
    app = GuessMaster(root)
    root.mainloop()
