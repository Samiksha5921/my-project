import tkinter as tk
from tkinter import *
from tkinter import messagebox
import random

win = tk.Tk()
win.geometry("750x750")
win.title("Number Guessing Game")
win.configure(bg="light pink")

# 🔢 Variables
hint = StringVar()
score = IntVar()
final_score = IntVar()
guess = IntVar()
tries = IntVar()

# 🎯 Random number
num = random.randint(1,50)

# 🔧 Initial values
hint.set("Guess a number between 1 to 50")
score.set(5)
final_score.set(score.get())
tries.set(0)

# 🔄 Restart function
def restart():
    global num
    num = random.randint(1,50)
    score.set(5)
    final_score.set(score.get())
    hint.set("Game Restarted! Guess again")
    guess.set(0)
    tries.set(0)

# 🎮 Main function
def fun():
    try:
        x = guess.get()
    except:
        hint.set("Enter valid number")
        return

    if score.get() > 0:
        tries.set(tries.get() + 1)

        if x > 50 or x < 1:
            hint.set("Invalid! Enter 1 to 50")
            score.set(score.get() - 1)

        elif num == x:
            hint.set("🎉 Congratulations YOU WON!!!")
            messagebox.showinfo("Result", "You Won 🎉")
            score.set(score.get() - 1)

        elif num > x:
            hint.set("Too low! Guess higher ⬆️")
            score.set(score.get() - 1)

        else:
            hint.set("Too high! Guess lower ⬇️")
            score.set(score.get() - 1)

        final_score.set(score.get())

    else:
        hint.set(f"❌ Game Over! Number was {num}")
        messagebox.showinfo("Game Over", f"You Lost! Number was {num}")

# 🖊️ UI Elements
Entry(win, textvariable=guess, width=3, font=('Ubuntu', 50), relief=GROOVE)\
    .place(relx=0.5, rely=0.3, anchor=CENTER)

Entry(win, textvariable=hint, width=50, font=('Courier', 15), relief=GROOVE, bg='orange')\
    .place(relx=0.5, rely=0.7, anchor=CENTER)

Entry(win, textvariable=final_score, width=3, font=('Ubuntu', 24), relief=GROOVE)\
    .place(relx=0.65, rely=0.85, anchor=CENTER)

Label(win, text='I challenge you to guess the number', font=("Courier", 25), bg="light pink")\
    .place(relx=0.5, rely=0.1, anchor=CENTER)

Label(win, text='Score out of 5', font=("Courier", 20), bg="light pink")\
    .place(relx=0.3, rely=0.85, anchor=CENTER)

Label(win, text='Tries:', font=("Courier", 20), bg="light pink")\
    .place(relx=0.7, rely=0.15, anchor=CENTER)

Label(win, textvariable=tries, font=("Courier", 20), bg="light pink")\
    .place(relx=0.8, rely=0.15, anchor=CENTER)

# 🔘 Buttons
Button(win, width=8, text='CHECK', font=('Courier', 25), command=fun, relief=GROOVE, bg='light blue')\
    .place(relx=0.5, rely=0.5, anchor=CENTER)

Button(win, width=10, text='RESTART', font=('Courier', 15), command=restart, bg='yellow')\
    .place(relx=0.85, rely=0.9, anchor=CENTER)

win.mainloop()
