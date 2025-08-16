from tkinter import Label, Button, Entry, Text, END
import tkinter as tk

screen = tk.Tk()
screen.title("Simple interest calc")
screen.geometry("400x400")
tb = Text(height=3)

p = Label(text= "How much money have you borrowed?", fg = "white", bg = "grey", height = 1, width = 30)
pe = Entry()

r = Label(text= "What is the rate?", fg = "white", bg = "grey", height = 1, width = 30)
re = Entry()

t = Label(text= "how long have you borrowed the money (in years)?", fg = "white", bg = "grey", height = 1, width = 45)
te = Entry()

def simple():
    P = float(pe.get())
    R = float(re.get())
    T = float(te.get())
    int = P + ((P * R * T)/100)
    print(f"In simple intrest, you owe ${int}.")

btn = Button(text = "Calulate", command=simple, height=1, bg="#7071AD", fg = 'white')

btn.pack()
p.pack()
pe.pack()
r.pack()
re.pack()
t.pack()
te.pack()

screen.mainloop()