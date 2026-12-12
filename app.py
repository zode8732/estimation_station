import json
from tkinter import *
import tkinter as tk
import sys
from questions import *

# OS-specific ratio to adjust for platform differences
if sys.platform == "darwin":  # macOS
    ratio = 1.375
else:  # windows and linux
    ratio = 1.0

default_font = 'BIZ UDMincho' if sys.platform == "darwin" else 'Sans'
font_size = int(12 * ratio)
exp_input = None
exp_output = None
score = 0
q_num = 0
points = None

def start_estimation():
    print("Estimation started")
    global points
    points = tk.Label(frame, text=f"score: {score:.2f}", font=(default_font, font_size))
    points.pack(anchor='center')
    button.configure(text= "submit", command=submit_ans)
    entry.configure(background="grey")
    questioning()

def questioning():
    label.configure(text=change_exp())


def change_exp():
    global exp_input, exp_output
    questions = get_questions()
    randomize_questions(questions)
    global q_num
    exp_input = questions[q_num]["answer"]
    exp_output = questions[q_num]["question"]
    q_num += 1
    if q_num >= len(questions):
        q_num = 0
    return exp_output

def submit_ans():
    try:
        input = int(entry.get())
        from scoring import calculate_score
        global score
        score += calculate_score(input, exp_input)
        points.configure(text=f"score: {score:.2f}")
        questioning()
    except ValueError:
        print("invalid input. please enter a valid integer.")

root = tk.Tk()
root.title("Estimation Station")
# root.iconphoto(True, tk.PhotoImage(file='temp icon.png'))
root.geometry("720x360")
frame = tk.Frame(root)
frame.place(relx=0.5, rely=0.5, anchor='center')

label = tk.Label(frame, text="EstimationStation", font=(default_font, font_size))
label.pack(anchor='center')
entry = tk.Entry(frame, font=(default_font, font_size))
entry.pack(anchor='center')
button = tk.Button(frame, text="click to start", command=start_estimation, font=(default_font, font_size))
button.pack(anchor='center')

root.mainloop()