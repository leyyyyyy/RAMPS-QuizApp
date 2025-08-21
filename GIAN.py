import tkinter as tk
from tkinter import messagebox
## Steps to Reproduce
# 1. Backend
# 2. Frontend
# 3. Debugging

# Problem Description:


# Backend: I would probably use a Dictionary for this, but it seems like they want us to solve it using lists.

quiz_items = 1

questions = [
{
    "question": "Who is the best Touhou character?",
    "options": ["Hakurei Reimu", "Kirisame Marisa", "Kochiya Sanae", "Flandre Scarlet"],
    "answer": "Flandre Scarlet",
},
{
    "question": "What Touhou game has an additional Phantasm stage?",
    "options": ["Perfect Cherry Blossom", "Imperishable Night","Mountain of Faith", "Subterranean Animism"],
    "answer": "Perfect Cherry Blossom",
},
{
    "question": "How many mainline Touhou games are there?",
    "options": ["18", "19","20", "21"],
    "answer": "20",
}
]

# questions = []

class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Quiz App")

        #Set window size
        self.root.geometry("640x480")
        self.root.resizable(False, False)

        # Question Number Label
        self.question_number_label = tk.Label(root, text="Question 1 of 1", font=("Arial", 12, "bold"))
        self.question_number_label.pack(pady=5)

        # Question Label
        self.question_label = tk.Label(root, text="", font=("Arial", 12))
        self.question_label.pack(pady=5)

        # Option Buttons
        self.option_buttons = []
        for index in range(4):
            option_button = OptionButton(index + 1)
            option_button.button.pack(pady=5)
            self.option_buttons.append(option_button)

        self.quiz_manager = QuizManager(self)

        if not self.quiz_manager.initialize_questions(questions):
            print("Invalid questions set!")
            self.root.destroy()
        else:
            self.quiz_manager.start_quiz()

    def question_selected(self, answer):
        self.quiz_manager.check_answer(answer)
        try:
            self.quiz_manager.process_new_question(self.quiz_manager.questions[self.quiz_manager.current_question_number - 1])
        except:
        #too lazy to actually handle this right now lol
        #will actually do it decently next time
            messagebox.showinfo("Result", f"Your Score: {self.quiz_manager.score}/{self.quiz_manager.total_questions}")
            self.root.destroy()

    def set_button_status(self, status):
        for option_button in self.option_buttons:
            option_button.selectable = status

class QuizManager:
    def __init__(self, parent):
        self.parent = parent
    def initialize_questions(self, questions):
        self.questions = questions
        self.total_questions = len(questions)
        self.score = 0
        # Returns false if question length is invalid (negative or zero question length)
        return self.total_questions > 0
    
    def start_quiz(self):
        self.current_question_number = 1
        self.process_new_question(questions[0])

    def process_new_question(self, question):
        if self.current_question_number > self.total_questions:
            self.parent.set_button_status(False)
        else:
            self.current_question = question
            self.parent.question_number_label.config(text=f"Question {self.current_question_number} of {self.total_questions}")
            self.parent.question_label.config(text=question["question"])
            option_index = 0
            for option_button in self.parent.option_buttons:
                option_button.change_text(question["options"][option_index])
                option_index += 1
            self.current_question_number += 1
    def check_answer(self, answer):
        if answer == self.current_question["answer"]:
            self.score += 1
            print(self.score)

class OptionButton:
    def __init__(self, id):
        self.id = id
        self.selectable = True
        self.button = tk.Button(root, text="HI", font=("Arial", 12, "bold"), width=25, height = 2, command=self.button_selected)
    def button_selected(self):
        if not self.selectable:
            pass
        else:
            app.question_selected(self.current_answer)
    def change_text(self, new_text):
        self.current_answer = new_text
        self.button.config(text=new_text)

if __name__ == "__main__":
    root = tk.Tk()
    app = QuizApp(root)
    root.mainloop()