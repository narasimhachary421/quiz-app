import tkinter as tk
from tkinter import messagebox
import json

TIME_LIMIT = 30

class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Quiz Application")
        self.root.geometry("600x500")
        self.root.configure(bg='#f0f0f0')
        
        self.questions = self.load_questions()
        self.score = 0
        self.q_index = 0
        self.selected_option = tk.StringVar()
        self.time_left = TIME_LIMIT
        self.timer_id = None
        self.answer_submitted = False
        
        self.create_widgets()
        self.display_question()
    
    def create_widgets(self):
        self.main_frame = tk.Frame(self.root, bg='#f0f0f0', padx=20, pady=20)
        self.main_frame.pack(fill='both', expand=True)
        
        self.top_frame = tk.Frame(self.main_frame, bg='#f0f0f0')
        self.top_frame.pack(fill='x', pady=10)
        
        self.question_number = tk.Label(self.top_frame, text="", font=("Arial", 14, "bold"), bg='#f0f0f0')
        self.question_number.pack(side='left')
        
        self.timer_label = tk.Label(self.top_frame, text="", font=("Arial", 14, "bold"), fg="red", bg='#f0f0f0')
        self.timer_label.pack(side='right')
        
        self.question_frame = tk.Frame(self.main_frame, bg='white', relief='raised', bd=2)
        self.question_frame.pack(fill='x', pady=10)
        
        self.question_label = tk.Label(self.question_frame, text="", font=("Arial", 12), 
                                      wraplength=550, justify='left', bg='white', padx=20, pady=20)
        self.question_label.pack()
        
        self.options_frame = tk.Frame(self.main_frame, bg='#f0f0f0')
        self.options_frame.pack(fill='x', pady=10)
        
        self.radiobuttons = []
        for i in range(4):
            rb_frame = tk.Frame(self.options_frame, bg='#f0f0f0')
            rb_frame.pack(fill='x', pady=5)
            rb = tk.Radiobutton(rb_frame, text="", variable=self.selected_option, 
                               value="", font=("Arial", 11), bg='#f0f0f0', 
                               command=self.check_answer, width=30, anchor='w')
            rb.pack(side='left', padx=20)
            self.radiobuttons.append(rb)
        
        self.feedback_label = tk.Label(self.main_frame, text="", font=("Arial", 12, "bold"), bg='#f0f0f0')
        self.feedback_label.pack(pady=5)
        
        self.correct_answer_label = tk.Label(self.main_frame, text="", font=("Arial", 11), bg='#f0f0f0', fg='green')
        self.correct_answer_label.pack(pady=5)
        
        self.next_button = tk.Button(self.main_frame, text="Next Question", font=("Arial", 12),
                                   bg='#4CAF50', fg='white', padx=30, pady=10, command=self.next_question)
        self.next_button.pack(pady=10)
    
    def display_question(self):
        self.answer_submitted = False
        self.feedback_label.config(text="")
        self.correct_answer_label.config(text="")
        
        if self.timer_id:
            self.root.after_cancel(self.timer_id)
        
        self.time_left = TIME_LIMIT
        self.update_timer()
        
        q = self.questions[self.q_index]
        self.question_number.config(text=f"Question {self.q_index + 1} of {len(self.questions)}")
        self.question_label.config(text=q["question"])
        self.selected_option.set("")
        
        for i, option in enumerate(q['options']):
            self.radiobuttons[i].config(text=option, value=option, state='normal', fg='black')
    
    def check_answer(self):
        if self.answer_submitted:
            return
        
        self.answer_submitted = True
        selected = self.selected_option.get()
        correct_answer = self.questions[self.q_index]['answer']
        
        for rb in self.radiobuttons:
            rb.config(state='disabled')
        
        if self.timer_id:
            self.root.after_cancel(self.timer_id)
        
        if selected == correct_answer:
            self.score += 1
            self.feedback_label.config(text="Correct! Well done!", fg="green")
        else:
            self.feedback_label.config(text="Incorrect!", fg="red")
            self.correct_answer_label.config(text=f"Correct answer: {correct_answer}")
            
            for rb in self.radiobuttons:
                if rb['value'] == correct_answer:
                    rb.config(fg='green')
                elif rb['value'] == selected:
                    rb.config(fg='red')
    
    def update_timer(self):
        self.timer_label.config(text=f"Time Left: {self.time_left} seconds")
        if self.time_left > 0 and not self.answer_submitted:
            self.time_left -= 1
            self.timer_id = self.root.after(1000, self.update_timer)
        elif self.time_left == 0 and not self.answer_submitted:
            self.time_up()
    
    def time_up(self):
        self.answer_submitted = True
        selected = self.selected_option.get()
        correct_answer = self.questions[self.q_index]['answer']
        
        if selected and selected == correct_answer:
            self.score += 1
            self.feedback_label.config(text="Time's up! But your answer was correct!", fg="orange")
        else:
            self.feedback_label.config(text="Time's up!", fg="orange")
            self.correct_answer_label.config(text=f"Correct answer: {correct_answer}")
            
            for rb in self.radiobuttons:
                if rb['value'] == correct_answer:
                    rb.config(fg='green')
                elif selected and rb['value'] == selected:
                    rb.config(fg='red')
        
        for rb in self.radiobuttons:
            rb.config(state='disabled')
    
    def load_questions(self):
        try:
            with open("questions.json", "r") as f:
                return json.load(f)
        except:
            messagebox.showerror("Error", "Could not load questions.json")
            return []
    
    def next_question(self):
        if not self.answer_submitted:
            messagebox.showwarning("Warning", "Please select an answer first!")
            return
        
        self.q_index += 1
        if self.q_index < len(self.questions):
            self.display_question()
        else:
            self.show_result()
    
    def show_result(self):
        self.main_frame.pack_forget()
        
        result_frame = tk.Frame(self.root, bg='#f0f0f0', padx=50, pady=50)
        result_frame.pack(fill='both', expand=True)
        
        tk.Label(result_frame, text="Quiz Completed!", font=("Arial", 20, "bold"), 
                bg='#f0f0f0', fg='green').pack(pady=20)
        
        tk.Label(result_frame, text=f"Your Score: {self.score}/{len(self.questions)}", 
                font=("Arial", 16), bg='#f0f0f0').pack(pady=10)
        
        percentage = (self.score / len(self.questions)) * 100
        tk.Label(result_frame, text=f"Percentage: {percentage:.1f}%", 
                font=("Arial", 14), bg='#f0f0f0').pack(pady=10)
        
        if percentage >= 80:
            remark = "Excellent!"
        elif percentage >= 60:
            remark = "Good job!"
        elif percentage >= 40:
            remark = "Not bad!"
        else:
            remark = "Keep practicing!"
            
        tk.Label(result_frame, text=remark, font=("Arial", 16, "bold"), 
                bg='#f0f0f0').pack(pady=20)
        
        tk.Button(result_frame, text="Exit", font=("Arial", 12), 
                 command=self.root.destroy, bg='#ff4444', fg='white',
                 padx=20, pady=10).pack(pady=20)

if __name__ == "__main__":
    root = tk.Tk()
    app = QuizApp(root)
    root.mainloop()