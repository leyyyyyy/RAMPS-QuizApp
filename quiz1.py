import tkinter as tk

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

answers = [2, 1, 1]

class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title(QuizApp)

        self.option_buttons = []
        for i in range(4):
            btn 


