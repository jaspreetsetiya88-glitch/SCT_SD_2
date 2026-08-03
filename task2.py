import tkinter as tk
from tkinter import ttk
import random


class GuessingGame:
    def __init__(self, root):
        self.root = root
        self.root.title("SCT_SD_2 - Random Number Guessing Game")
        self.root.geometry("420x330")
        self.root.resizable(False, False)

        # Game Variables
        self.secret_number = random.randint(1, 100)
        self.attempts = 0

        # Main Frame
        self.frame = ttk.Frame(root, padding="20")
        self.frame.grid(row=0, column=0)

        # Title
        self.title_label = ttk.Label(
            self.frame,
            text="🎯 Random Number Guessing Game",
            font=("Helvetica", 16, "bold")
        )
        self.title_label.grid(row=0, column=0, columnspan=2, pady=(0, 10))

        # Instructions
        self.sub_label = ttk.Label(
            self.frame,
            text="I'm thinking of a number between 1 and 100.\nCan you guess it?",
            font=("Helvetica", 10)
        )
        self.sub_label.grid(row=1, column=0, columnspan=2, pady=(0, 15))

        # Input
        ttk.Label(
            self.frame,
            text="Enter your guess:"
        ).grid(row=2, column=0, sticky=tk.W, pady=5)

        self.entry_guess = ttk.Entry(self.frame, width=12)
        self.entry_guess.grid(row=2, column=1, pady=5)
        self.entry_guess.focus()

        # Submit Button
        self.btn_guess = ttk.Button(
            self.frame,
            text="Submit Guess",
            command=self.check_guess
        )
        self.btn_guess.grid(row=3, column=0, columnspan=2, pady=15)

        # Feedback
        self.label_feedback = ttk.Label(
            self.frame,
            text="Enter your first guess!",
            font=("Helvetica", 11)
        )
        self.label_feedback.grid(row=4, column=0, columnspan=2, pady=5)

        # Attempts
        self.label_attempts = ttk.Label(
            self.frame,
            text="Attempts: 0",
            font=("Helvetica", 10)
        )
        self.label_attempts.grid(row=5, column=0, columnspan=2)

        # Play Again Button (Hidden Initially)
        self.btn_reset = ttk.Button(
            self.frame,
            text="Play Again",
            command=self.reset_game
        )

        # Press Enter to Submit Guess
        self.entry_guess.bind("<Return>", lambda event: self.check_guess())

    def check_guess(self):
        try:
            user_guess = int(self.entry_guess.get())

            if user_guess < 1 or user_guess > 100:
                self.label_feedback.config(
                    text="⚠️ Please enter a number between 1 and 100."
                )
                return

            self.attempts += 1
            self.label_attempts.config(text=f"Attempts: {self.attempts}")

            difference = abs(user_guess - self.secret_number)

            if user_guess == self.secret_number:
                self.label_feedback.config(
                    text=f"🎉 Congratulations! You guessed it in {self.attempts} attempts!"
                )
                self.end_game()

            elif user_guess < self.secret_number:
                if difference <= 5:
                    self.label_feedback.config(
                        text="🔥 Very close! Try a little higher."
                    )
                else:
                    self.label_feedback.config(
                        text="📉 Too low! Try again."
                    )

            else:
                if difference <= 5:
                    self.label_feedback.config(
                        text="🔥 Very close! Try a little lower."
                    )
                else:
                    self.label_feedback.config(
                        text="📈 Too high! Try again."
                    )

        except ValueError:
            self.label_feedback.config(
                text="❌ Please enter a valid whole number."
            )

        self.entry_guess.delete(0, tk.END)

    def end_game(self):
        self.btn_guess.config(state="disabled")
        self.entry_guess.config(state="disabled")

        self.btn_reset.grid(
            row=6,
            column=0,
            columnspan=2,
            pady=15
        )

    def reset_game(self):
        self.secret_number = random.randint(1, 100)
        self.attempts = 0

        self.label_attempts.config(text="Attempts: 0")
        self.label_feedback.config(text="Enter your first guess!")

        self.entry_guess.config(state="normal")
        self.btn_guess.config(state="normal")

        self.entry_guess.delete(0, tk.END)
        self.entry_guess.focus()

        self.btn_reset.grid_remove()


# Start Application
root = tk.Tk()
game = GuessingGame(root)
root.mainloop()