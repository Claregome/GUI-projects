from tkinter import *

root = Tk()
root.geometry("300x200")

gender_var = IntVar()

male_check = Checkbutton(root, text="Male", variable=gender_var, onvalue=1, offvalue=0)
male_check.pack()

female_check = Checkbutton(root, text="Female", variable=gender_var, onvalue=2, offvalue=0)
female_check.pack()

root.mainloop()
