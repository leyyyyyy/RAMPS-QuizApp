import tkinter as tk
from tkinter import messagebox

# Quiz Data
questions = [
    "What is the capital of France?",
    "Which planet is known as the Red Planet?",
    "Who developed the theory of relativity?",
]

options = [
    ["Berlin", "Madrid", "Paris", "Rome"],
    ["Earth", "Mars", "Jupiter", "Venus"],
    ["Isaac Newton", "Albert Einstein", "Nikola Tesla", "Galileo Galilei"],
]

answers = [2, 1, 1]  # indexes of correct answers

class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Quiz App")
        self.root.geometry("600x500")
        self.root.resizable(False, False)
        self.root.configure(bg="#F8F3CE")

        self.q_no = 0
        self.score = 0
        self.selections = [None] * len(questions)

        # Main Frame
        self.main_frame = tk.Frame(root, bg="#F8F3CE")
        self.main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        # Question Number Label
        self.q_number_label = tk.Label(
            self.main_frame,
            text="",
            font=("Helvetica", 14, "bold"),
            bg="#F8F3CE",
            fg="#57564F"
        )
        self.q_number_label.pack(pady=10)

        # Question Label
        self.question_label = tk.Label(
            self.main_frame,
            text="",
            font=("Helvetica", 16, "bold"),
            wraplength=550,
            justify="left",
            bg="#F8F3CE",
            fg="#57564F"
        )
        self.question_label.pack(pady=20)

        # Options Frame
        self.options_frame = tk.Frame(self.main_frame, bg="#F8F3CE")
        self.options_frame.pack(fill="both", expand=True)

        # Option Buttons (with rounded corners)
        self.option_buttons = []
        for i in range(4):
            btn = tk.Button(
                self.options_frame,
                text="",
                font=("Helvetica", 12),
                width=20,
                height=2,
                relief="flat",
                bg="#DDDAD0",
                fg="#57564F",
                activebackground="#7A7A73",
                activeforeground="#F8F3CE",
                bd=0,
                highlightthickness=0,
                command=lambda idx=i: self.select_option(idx)
            )
            btn.pack(pady=8, fill="x", ipady=5, ipadx=5)
            btn.bind("<Enter>", lambda e, b=btn: b.config(bg="#7A7A73", fg="#F8F3CE"))
            btn.bind("<Leave>", lambda e, b=btn: b.config(bg="#DDDAD0", fg="#57564F") if b not in [ob for ob in self.option_buttons if ob.cget("bg") == "#57564F"] else None)
            self.option_buttons.append(btn)

        # Navigation Frame
        self.nav_frame = tk.Frame(self.main_frame, bg="#F8F3CE")
        self.nav_frame.pack(pady=20)

        # Previous Button
        self.prev_button = tk.Button(
            self.nav_frame,
            text="Previous",
            command=self.prev_question,
            font=("Helvetica", 12, "bold"),
            bg="#57564F",
            fg="#F8F3CE",
            activebackground="#7A7A73",
            activeforeground="#F8F3CE",
            bd=0,
            padx=10,
            pady=5,
            relief="flat"
        )
        self.prev_button.grid(row=0, column=0, padx=10)

        # Next Button
        self.next_button = tk.Button(
            self.nav_frame,
            text="Next",
            command=self.next_question,
            font=("Helvetica", 12, "bold"),
            bg="#57564F",
            fg="#F8F3CE",
            activebackground="#7A7A73",
            activeforeground="#F8F3CE",
            bd=0,
            padx=10,
            pady=5,
            relief="flat"
        )
        self.next_button.grid(row=0, column=1, padx=10)

        self.load_question()

    def load_question(self):
        """Load question and options"""
        self.q_number_label.config(text=f"Question {self.q_no + 1} of {len(questions)}")
        self.question_label.config(text=questions[self.q_no])

        for i, option in enumerate(options[self.q_no]):
            self.option_buttons[i].config(text=option, bg="#DDDAD0", fg="#57564F")

        if self.selections[self.q_no] is not None:
            self.highlight_selection(self.selections[self.q_no])

        self.prev_button.config(state="normal" if self.q_no > 0 else "disabled")
        self.next_button.config(text="Finish" if self.q_no == len(questions) - 1 else "Next")

    def select_option(self, idx):
        """Change color when option is selected"""
        self.selections[self.q_no] = idx
        self.highlight_selection(idx)

    def highlight_selection(self, idx):
        """Highlight the selected button"""
        for i, btn in enumerate(self.option_buttons):
            if i == idx:
                btn.config(bg="#57564F", fg="#F8F3CE")
            else:
                btn.config(bg="#DDDAD0", fg="#57564F")

    def next_question(self):
        """Go to next question or finish"""
        if self.selections[self.q_no] is None:
            messagebox.showwarning("Warning", "Please select an answer!")
            return

        if self.q_no < len(questions) - 1:
            self.q_no += 1
            self.load_question()
        else:
            self.show_result()

    def prev_question(self):
        """Go to previous question"""
        if self.q_no > 0:
            self.q_no -= 1
            self.load_question()

    def show_result(self):
        """Show final score and detailed results in the current window"""
        self.score = sum(1 for i, sel in enumerate(self.selections) if sel == answers[i])

        # Clear the current window
        for widget in self.main_frame.winfo_children():
            widget.destroy()

        # Title
        tk.Label(
            self.main_frame,
            text=f"Your Score: {self.score}/{len(questions)}",
            font=("Helvetica", 18, "bold"),
            bg="#F8F3CE",
            fg="#57564F"
        ).pack(pady=20)

        # Results Frame
        results_frame = tk.Frame(self.main_frame, bg="#F8F3CE")
        results_frame.pack(fill="both", expand=True)

        # Canvas and Scrollbar
        canvas = tk.Canvas(results_frame, bg="#F8F3CE", highlightthickness=0)
        scrollbar = tk.Scrollbar(results_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg="#F8F3CE")

        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Display each question and answer
        for i, question in enumerate(questions):
            user_answer = self.selections[i]
            correct_answer = answers[i]

            # Question
            tk.Label(
                scrollable_frame,
                text=f"Q{i+1}: {question}",
                font=("Helvetica", 12, "bold"),
                anchor="w",
                justify="left",
                bg="#F8F3CE",
                fg="#57564F"
            ).pack(fill="x", pady=5)

            # User's answer
            user_answer_text = options[i][user_answer] if user_answer is not None else "Not answered"
            tk.Label(
                scrollable_frame,
                text=f"Your answer: {user_answer_text}",
                font=("Helvetica", 10),
                anchor="w",
                bg="#F8F3CE",
                fg="#57564F"
            ).pack(fill="x")

            # Correct answer
            correct_answer_text = options[i][correct_answer]
            tk.Label(
                scrollable_frame,
                text=f"Correct answer: {correct_answer_text}",
                font=("Helvetica", 10, "bold"),
                anchor="w",
                bg="#F8F3CE",
                fg="#57564F" if user_answer == correct_answer else "#7A7A73"
            ).pack(fill="x")

            # Separator
            tk.Label(scrollable_frame, text="", bg="#F8F3CE").pack()

        # Close button
        tk.Button(
            self.main_frame,
            text="Close",
            command=self.root.destroy,
            font=("Helvetica", 12, "bold"),
            bg="#57564F",
            fg="#F8F3CE",
            activebackground="#7A7A73",
            activeforeground="#F8F3CE",
            bd=0,
            padx=10,
            pady=5,
            relief="flat"
        ).pack(pady=20)

# Run App
if __name__ == "__main__":
    root = tk.Tk()
    app = QuizApp(root)
    root.mainloop()
