from tkinter import *

root = Tk()


def my_click():
    my_label = Label(root, text="Look i clicked a button!")
    my_label.pack()


myButton = Button(root, text="Click me!", command=my_click)
myButton.pack()

root.mainloop()
