from tkinter import *

root = Tk()

root.title("A frame")

frame = LabelFrame(root, text="This is my Frame....", padx=50, pady=50)
frame.pack(padx=10, pady=10)

b = Button(frame, text="Dont click here")
b.pack()

root.mainloop()
