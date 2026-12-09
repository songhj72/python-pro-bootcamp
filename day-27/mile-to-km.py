import tkinter as tk

def button_clicked():
    # my_label.config(text="Button Got Clicked")
    miles = input.get()
    km = round(float(miles) * 1.60934, 2)
    label_km.config(text=km)

window = tk.Tk()
window.title("Mile to Km Converter")
window.config(padx=20, pady=20)

# Label1
label1 = tk.Label(text="is equal to", font=("Arial", 14, "normal"))
label1.grid(row=1, column=0)

# Entry
input = tk.Entry(width=10, font=("Arial", 14, "normal"))
input.grid(row=0, column=1)
input.focus()

# Label2
label_km = tk.Label(text="0", font=("Arial", 14, "normal"))
label_km.grid(row=1, column=1)

# Button
button = tk.Button(text="Calculate", command=button_clicked)
button.grid(row=3, column=1)

# Label3
label3 = tk.Label(text="Miles", font=("Arial", 14, "normal"))
label3.grid(row=0, column=2)

# Label4
label4 = tk.Label(text="Km", font=("Arial", 14, "normal"))
label4.grid(row=1, column=2)


window.mainloop()
