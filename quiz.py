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

        # Set fixed window size
        self.root.geometry("500x400")
        self.root.resizable(False, False)

        self.q_no = 0
        self.score = 0
        self.selections = [None] * len(questions)  # store selected answers

        # Question Number Label
        self.q_number_label = tk.Label(root, text="", font=("Arial", 12, "bold"))
        self.q_number_label.pack(pady=5)

        # Question Label
        self.question_label = tk.Label(root, text="", font=("Arial", 14), wraplength=450, justify="left")
        self.question_label.pack(pady=10)

        # Options (square buttons)
        self.option_buttons = []
        for i in range(4):
            btn = tk.Button(
                root, text="", font=("Arial", 12),
                width=25, height=2,
                relief="raised", bg="lightgray",
                command=lambda idx=i: self.select_option(idx)
            )
            btn.pack(pady=5)
            self.option_buttons.append(btn)

        # Navigation Buttons (Previous & Next)
        nav_frame = tk.Frame(root)
        nav_frame.pack(pady=20)

        self.prev_button = tk.Button(nav_frame, text="Previous", command=self.prev_question, font=("Arial", 12))
        self.prev_button.grid(row=0, column=0, padx=10)

        self.next_button = tk.Button(nav_frame, text="Next", command=self.next_question, font=("Arial", 12))
        self.next_button.grid(row=0, column=1, padx=10)

        self.load_question()

    def load_question(self):
        """Load question and options"""
        # Update question number
        self.q_number_label.config(text=f"Question {self.q_no + 1} of {len(questions)}")

        # Show question
        self.question_label.config(text=questions[self.q_no])

        # Reset option buttons
        for i, option in enumerate(options[self.q_no]):
            self.option_buttons[i].config(text=option, bg="lightgray", relief="raised")

        # Restore previous selection if available
        if self.selections[self.q_no] is not None:
            self.highlight_selection(self.selections[self.q_no])

        # Disable Previous on first question
        self.prev_button.config(state="normal" if self.q_no > 0 else "disabled")

        # Change Next to "Finish" on last question
        if self.q_no == len(questions) - 1:
            self.next_button.config(text="Finish")
        else:
            self.next_button.config(text="Next")

    def select_option(self, idx):
        """Change color when option is selected"""
        self.selections[self.q_no] = idx
        self.highlight_selection(idx)

    def highlight_selection(self, idx):
        """Highlight the selected button"""
        for i, btn in enumerate(self.option_buttons):
            if i == idx:
                btn.config(bg="lightblue", relief="sunken")
            else:
                btn.config(bg="lightgray", relief="raised")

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
        """Show final score"""
        # Calculate score
        self.score = sum(1 for i, sel in enumerate(self.selections) if sel == answers[i])
        messagebox.showinfo("Result", f"Your Score: {self.score}/{len(questions)}")
        self.root.destroy()


# Run App
if __name__ == "__main__":
    root = tk.Tk()
    app = QuizApp(root)
    root.mainloop()
