import tkinter as tk

def button_clicked():
    # my_label.config(text="Button Got Clicked")
    my_label.config(text=input.get())

window = tk.Tk()
window.title("My First GUI Program")
window.minsize(width=500, height=300)
window.config(padx=100, pady=200)

# Label
my_label = tk.Label(text="I am a label", font=("Arial", 24, "bold"))
my_label.config(text="New Text")
# my_label.pack(side="left")
# my_label.place(x=100, y=100)
my_label.grid(row=0, column=0)
my_label.config(padx=50, pady=50)

# Button
button = tk.Button(text="Click me", command=button_clicked)
button.grid(row=1, column=1)

# Button
button = tk.Button(text="New Button", command=button_clicked)
button.grid(row=0, column=2)

# Entry
# grid, pack 동시 사용 안됨
input = tk.Entry()
input.grid(row=2, column=3)


window.mainloop()
