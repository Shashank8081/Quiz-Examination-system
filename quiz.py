import tkinter as tk
from tkinter import messagebox
import random
import time

# -------------------------------
# QUIZ DATA (You can extend this)
# -------------------------------
quiz_data = {
    "Python": [
        {
            "question": "Who developed the Python language?",
            "options": ["Dennis Ritchie", "Bjarne Stroustrup", "Guido van Rossum", "James Gosling"],
            "answer": "Guido van Rossum"
        },
        {
            "question": "Which of the following is a mutable data type?",
            "options": ["tuple", "string", "list", "frozenset"],
            "answer": "list"
        },
        {
            "question": "Which keyword is used for function in Python?",
            "options": ["func", "define", "def", "function"],
            "answer": "def"
        },
        {
            "question": "Which library is used for data visualization in Python?",
            "options": ["NumPy", "Pandas", "Matplotlib", "Scikit-learn"],
            "answer": "Matplotlib"
        }
    ],
    "AI": [
        {
            "question": "What does AI stand for?",
            "options": ["Automatic Interface", "Artificial Intelligence", "Advanced Integration", "Analytical Input"],
            "answer": "Artificial Intelligence"
        },
        {
            "question": "Which algorithm is used in supervised learning?",
            "options": ["K-Means", "Apriori", "Linear Regression", "PCA"],
            "answer": "Linear Regression"
        },
        {
            "question": "Which search algorithm uses a heuristic function?",
            "options": ["BFS", "DFS", "A*", "Uniform Cost Search"],
            "answer": "A*"
        },
        {
            "question": "Which concept is related to learning from past data?",
            "options": ["Reinforcement", "Machine Learning", "Planning", "Perception"],
            "answer": "Machine Learning"
        }
    ]
}

# -------------------------------
# MAIN APPLICATION
# -------------------------------
class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🎓 QuizUp – Examination Mode")
        self.root.geometry("750x500")
        self.root.config(bg="#e3f2fd")
        self.root.resizable(False, False)

        self.username = ""
        self.subject = ""
        self.score = 0
        self.q_no = 0
        self.questions = []
        self.selected_option = tk.StringVar()
        self.timer_seconds = 60  # exam duration per question (in seconds)

        self.welcome_screen()

    # ---------------------------
    # WELCOME SCREEN
    # ---------------------------
    def welcome_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        tk.Label(self.root, text="🎯 QUIZUP EXAMINATION SYSTEM",
                 font=("Poppins", 22, "bold"), bg="#1976d2", fg="white", pady=15).pack(fill=tk.X)

        tk.Label(self.root, text="Enter Your Name:", font=("Poppins", 14), bg="#e3f2fd").pack(pady=(50, 10))
        self.name_entry = tk.Entry(self.root, font=("Poppins", 14), width=30, justify="center")
        self.name_entry.pack()

        tk.Label(self.root, text="Select Subject:", font=("Poppins", 14), bg="#e3f2fd").pack(pady=20)
        self.subject_var = tk.StringVar(value="Python")
        subjects = list(quiz_data.keys())
        for sub in subjects:
            tk.Radiobutton(self.root, text=sub, variable=self.subject_var, value=sub,
                           font=("Poppins", 12), bg="#e3f2fd").pack()

        start_button = tk.Button(self.root, text="Start Exam ➡", command=self.start_exam,
                                 bg="#1976d2", fg="white", font=("Poppins", 13, "bold"),
                                 relief="flat", padx=20, pady=8)
        start_button.pack(pady=40)

    # ---------------------------
    # START EXAM
    # ---------------------------
    def start_exam(self):
        self.username = self.name_entry.get().strip()
        self.subject = self.subject_var.get()

        if not self.username:
            messagebox.showwarning("Warning", "Please enter your name to start!")
            return

        self.questions = random.sample(quiz_data[self.subject], len(quiz_data[self.subject]))
        self.q_no = 0
        self.score = 0
        self.load_question_screen()

    # ---------------------------
    # LOAD QUESTION SCREEN
    # ---------------------------
    def load_question_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        tk.Label(self.root, text=f"Exam: {self.subject} | Candidate: {self.username}",
                 font=("Poppins", 14, "bold"), bg="#1565c0", fg="white", pady=10).pack(fill=tk.X)

        current_q = self.questions[self.q_no]
        self.selected_option.set(None)

        tk.Label(self.root, text=f"Q{self.q_no + 1}. {current_q['question']}",
                 font=("Poppins", 14, "bold"), bg="#e3f2fd", wraplength=650, justify="left").pack(pady=40)

        self.radio_buttons = []
        for i, option in enumerate(current_q["options"]):
            rb = tk.Radiobutton(self.root, text=option, variable=self.selected_option, value=option,
                                font=("Poppins", 12), bg="#e3f2fd", anchor="w", selectcolor="#bbdefb")
            rb.pack(fill=tk.X, padx=100, pady=5)
            self.radio_buttons.append(rb)

        # Timer label
        self.timer_label = tk.Label(self.root, text=f"Time left: {self.timer_seconds} sec",
                                    font=("Poppins", 12, "bold"), fg="#d32f2f", bg="#e3f2fd")
        self.timer_label.pack(pady=20)

        # Next button
        next_button = tk.Button(self.root, text="Next ➡", command=self.next_question,
                                bg="#1976d2", fg="white", font=("Poppins", 13, "bold"),
                                relief="flat", padx=20, pady=8)
        next_button.pack(pady=10)

        self.remaining_time = self.timer_seconds
        self.update_timer()

    # ---------------------------
    # TIMER FUNCTION
    # ---------------------------
    def update_timer(self):
        if self.remaining_time > 0:
            self.timer_label.config(text=f"Time left: {self.remaining_time} sec")
            self.remaining_time -= 1
            self.root.after(1000, self.update_timer)
        else:
            self.next_question(auto=True)

    # ---------------------------
    # NEXT QUESTION
    # ---------------------------
    def next_question(self, auto=False):
        current_q = self.questions[self.q_no]
        answer = self.selected_option.get()

        if not auto:
            if not answer:
                messagebox.showwarning("⚠️ Warning", "Please select an answer before moving on!")
                return

        if answer == current_q["answer"]:
            self.score += 1

        self.q_no += 1
        if self.q_no < len(self.questions):
            self.load_question_screen()
        else:
            self.show_result()

    # ---------------------------
    # RESULT SCREEN
    # ---------------------------
    def show_result(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        tk.Label(self.root, text="🏁 Examination Completed!",
                 font=("Poppins", 22, "bold"), bg="#42a5f5", fg="white", pady=20).pack(fill=tk.X)

        tk.Label(self.root, text=f"Candidate: {self.username}", font=("Poppins", 16, "bold"),
                 bg="#e3f2fd", fg="#0d47a1").pack(pady=10)

        tk.Label(self.root, text=f"Subject: {self.subject}", font=("Poppins", 14),
                 bg="#e3f2fd", fg="#1e88e5").pack()

        tk.Label(self.root, text=f"Your Score: {self.score}/{len(self.questions)}",
                 font=("Poppins", 18, "bold"), bg="#e3f2fd", fg="#2e7d32", pady=20).pack()

        remark = "🌟 Excellent!" if self.score == len(self.questions) else \
                 "👏 Good Job!" if self.score >= len(self.questions)*0.7 else \
                 "🙂 Fair Attempt!" if self.score >= len(self.questions)*0.4 else "💪 Keep Practicing!"
        tk.Label(self.root, text=remark, font=("Poppins", 16, "bold"),
                 bg="#e3f2fd", fg="#1b5e20").pack(pady=10)

        tk.Button(self.root, text="Exit", command=self.root.destroy,
                  bg="#1976d2", fg="white", font=("Poppins", 13, "bold"),
                  relief="flat", padx=20, pady=10).pack(pady=30)


# -------------------------------
# MAIN EXECUTION
# -------------------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = QuizApp(root)
    root.mainloop()
