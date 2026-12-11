import random
from tkinter import *
import pandas as pd

BACKGROUND_COLOR = "#B1DDC6"
current_card = {}
to_learn = {}
try:
    data  = pd.read_excel("./data/word_to_learn.xlsx")
except FileNotFoundError:
    original_csv = pd.read_excel("./data/english_words.xlsx")
    to_learn = original_csv.to_dict(orient="records")
else:
    to_learn = data.to_dict(orient="records")


def next_card():
    global current_card, flip_timer
    window.after_cancel(flip_timer)
    current_card = random.choice(to_learn)
    canvas.itemconfig(card_title, text="English", fill="black")
    canvas.itemconfig(card_word, text=current_card["English"], fill="black")
    canvas.itemconfig(card_image, image=card_front_image)
    flip_timer = window.after(ms=3000, func=flip_card)

def flip_card():
    canvas.itemconfig(card_title, text="한국어", fill="white")
    canvas.itemconfig(card_word, text=current_card["Korean"], fill="white")
    canvas.itemconfig(card_image, image=card_back_image)

def word_to_learn():
    to_learn.remove(current_card)
    pd.DataFrame(to_learn).to_excel("./data/word_to_learn.xlsx", index=False)
    next_card()

window = Tk()
window.title("Flashy")
window.configure(bg=BACKGROUND_COLOR, padx=50, pady=50)
flip_timer = window.after(ms=3000, func=flip_card)

card_front_image = PhotoImage(file="./images/card_front.png")
card_back_image = PhotoImage(file="./images/card_back.png")
canvas = Canvas(width=800, height=526, bg=BACKGROUND_COLOR, highlightthickness=0)
card_image = canvas.create_image(400, 263, image=card_front_image)
card_title = canvas.create_text(400, 150, text="", font=("Arial", 30, "italic"))
card_word  = canvas.create_text(400, 263, text="", font=("Arial", 40, "bold"))
canvas.grid(row=0, column=0, columnspan=2)

# Button
right_image = PhotoImage(file="./images/right.png")
button_right = Button(image=right_image, highlightthickness=0, command=word_to_learn)
button_right.grid(row=1, column=1)

wrong_image = PhotoImage(file="./images/wrong.png")
button_wrong = Button(image=wrong_image, highlightthickness=0, command=next_card)
button_wrong.grid(row=1, column=0)

next_card()

window.mainloop()

