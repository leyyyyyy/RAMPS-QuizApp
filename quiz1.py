import tkinter as tk
from tkinter import messagebox

# Quiz Data
questions = [
    "What is the capital of France?",
    "Which planet is known as the Red Planet?",
    "Who developed the theory of relativity?",
    "Who developed the theory of relativity?",
    "Who developed the theory of relativity?"
]

options = [
    ["Berlin", "Madrid", "Paris", "Rome"],
    ["Earth", "Mars", "Jupiter", "Venus"],
    ["Isaac Newton", "Albert Einstein", "Nikola Tesla", "Galileo Galilei"],
    ["Isaac Newton", "Albert Einstein", "Nikola Tesla", "Galileo Galilei"],
    ["Isaac Newton", "Albert Einstein", "Nikola Tesla", "Galileo Galilei"],
]

answers = [2, 1, 1, 1, 1]  # indexes of correct answers


class QuizApp:
    def __init__(self, root):

        self.root = root
        self.root.title("Quiz App")
        self.font = "Tahoma"
        self.background_color = "white"
        self.button_color = "black"
        root.tk_setPalette(background="#FFFFFF")

        # Set fixed window size
        self.root.geometry("700x500")
        self.root.resizable(False, False)
        
        self.root["bg"] = self.background_color

        self.q_no = 0
        self.score = 0
        self.selections = [None] * len(questions)  # store selected answers

        # ---------- START SCREEN ----------
        self.start_frame = tk.Frame(self.root, bg=self.background_color)
        tk.Label(self.start_frame, text="Welcome to the Quiz!", font=(self.font, 20, "bold"), bg=self.background_color).pack(pady=30)
        tk.Button(self.start_frame, text="Start Quiz", font=(self.font, 14), bg="lightgrey", command=self.start_quiz).pack(pady=20)
        self.start_frame.pack(expand=True)

        # ---------- QUIZ FRAME (hidden at first) ----------
        self.quiz_frame = tk.Frame(self.root)

        # Question Number Label
        self.q_number_label = tk.Label(self.quiz_frame, text="", font=(self.font, 14), background=self.background_color)
        self.q_number_label.pack(pady=5)

        # Question Label
        self.question_label = tk.Label(self.quiz_frame, text="", font=(self.font, 17), wraplength=375, justify="left", background=self.background_color)
        self.question_label.pack(pady=10)

        # Options (square buttons)
        self.option_buttons = []
        for i in range(4):
            btn = tk.Button(
                self.quiz_frame, text="", font=(self.font, 12),
                width=40, height=1,
                fg=self.button_color,
                bg="lightgray",
                activebackground='darkgrey',
                bd=0,
                command=lambda idx=i: self.select_option(idx)
            )
            btn.pack(pady=4)
            self.option_buttons.append(btn)

        # Navigation Buttons (Previous & Next)
        nav_frame = tk.Frame(self.quiz_frame)
        nav_frame.pack(pady=20)

        self.prev_button = tk.Button(nav_frame, 
                                     text="Previous", 
                                     command=self.prev_question, 
                                     font=(self.font, 12),
                                     borderwidth=0,
                                     bg="lightgrey")
        self.prev_button.grid(row=0, column=0, padx=20)

        self.next_button = tk.Button(nav_frame, 
                                     text="Next", 
                                     command=self.next_question, 
                                     font=(self.font, 12), 
                                     borderwidth=0,
                                     bg="lightgrey")
        self.next_button.grid(row=0, column=1, padx=20)

    def start_quiz(self):
        """Show quiz frame and hide start screen"""
        self.start_frame.pack_forget()
        self.quiz_frame.place(relx=.25, rely=.15)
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
                btn.config(bg="darkgray")
            else:
                btn.config(bg="lightgray")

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
        scorePercent = round((self.score / len(questions)) * 100)

        # clear window
        for widget in self.root.winfo_children():
            widget.destroy()

        self.score_frame = tk.Frame(self.root)
        # title
        tk.Label(self.score_frame, text=f"Score: {self.score} / {len(questions)} | {scorePercent}%", font=(self.font, 16, "bold")).pack()

        # pass or fail feedback
        if scorePercent >= 75:
            tk.Label(self.score_frame, text=f"PASS", font=(self.font, 16, "bold")).pack()
        else:
            tk.Label(self.score_frame, text=f"FAIL", font=(self.font, 16, "bold")).pack()

        self.score_frame.pack(pady=20)
        
        scroll_frame = ScrollableFrame(self.root)
       
        tk.Label(scroll_frame.scrollable_frame, text= "Question Results", font=(self.font, 16, "bold"), bg="#eeeded").pack(pady=10)
        for index, question in enumerate(questions):
            QuestionResult(self.root, index, question, scroll_frame.scrollable_frame, self.font, self.selections)

        scroll_frame.pack()


class QuestionResult:
    def __init__(self, root, q_no, q, frame, font, selections):
        self.root = root
        self.q_no = q_no
        self.q = q
        self.bg_color = "#ffffff"

        if options[q_no][selections[q_no]] == options[q_no][answers[q_no]]:
            self.bg_color = "#a6ce9d"  
        else:
            self.bg_color = "#ce9d9d"

        q_frame = tk.Frame(frame,  
                            width=600,
                            bg = self.bg_color)
        tk.Label(q_frame, 
                 text= q, 
                 justify='left', 
                 bg = self.bg_color,
                 font=(font, 12, "bold")).pack(fill="x", padx=10, pady=2)
        
        tk.Label(q_frame, 
                 text= f"Your answer: {options[q_no][selections[q_no]]}", 
                 font=(font, 12), 
                 bg = self.bg_color,
                 justify='left').pack(padx=10, pady=2)
        tk.Label(q_frame, 
                 text= f"Correct Answer: {options[q_no][answers[q_no]]}", 
                 font=(font, 12), 
                 bg = self.bg_color,
                 justify='left').pack(padx=10, pady=2)

        q_frame.pack(anchor="center",  fill="x", expand=True, pady=10)



class ScrollableFrame(tk.Frame):
    def __init__(self, container, *args, **kwargs):
        super().__init__(container, *args, **kwargs)
        canvas = tk.Canvas(self, height=350, width=600, bg="#eeeded")
        scrollbar = tk.Scrollbar(self, orient="vertical", command=canvas.yview)
        self.scrollable_frame = tk.Frame(canvas, bg="#eeeded")

        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(
                scrollregion=canvas.bbox("all")
            )
        )
        canvas.create_window((300,0), window=self.scrollable_frame, anchor="n")

        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")


# Run App
if __name__ == "__main__":
    root = tk.Tk()
    app = QuizApp(root)
    root.mainloop()
