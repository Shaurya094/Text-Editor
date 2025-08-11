from tkinter import Tk, Label, Button, Entry, Frame, Text, END, RAISED
import tkinter as tk
from tkinter .filedialog import askopenfilename, asksaveasfilename

screen = tk.Tk()
screen.title("Text editor")
screen.geometry("600x500")

screen.rowconfigure(0, weight=1)
screen.columnconfigure(0, weight=1)

def openfile():
    filepath = askopenfilename(
        title = "Open File", 
        filetypes = [("Text Files", "*.txt"), ("All files", "*.*")],
    )

    if not filepath:
        return
        
    txt_edit.delete(1.0, END)
    with open(filepath, "r") as input_file:
        text = input_file.read()
        txt_edit.insert(END, text)
        input_file.close()
    screen.title(f"Text Editor ({filepath})")

def savefile():
    filepath = asksaveasfilename(
        defaultextension= "txt",
        filetypes = [("Text Files", "*.txt"), ("All files", "*.*")],
    )
    if not filepath:
        return
    with open(filepath, "w") as output_file:
        text = txt_edit.get(1.0, END)
        output_file.write(text)
    screen.title(f"Text Editor ({filepath})")

txt_edit = Text(screen)
fr_buttons = Frame(screen, relief=RAISED, bd=2)
btn_open = Button(fr_buttons, text="Open", command=openfile)
btn_save = Button(fr_buttons, text="Save As...", command=savefile)

btn_open.grid(row=0, column=0, sticky="ew", padx=5, pady=5)
btn_save.grid(row=0, column=0, sticky="ew", padx=5)

fr_buttons.grid(row=0, column=0, sticky="ns")
txt_edit.grid(row=0, column=0, sticky="nsew")

screen.mainloop()