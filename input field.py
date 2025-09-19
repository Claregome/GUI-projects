from tkinter import *

root = Tk()

e = Entry(root, width=50)
e.pack()
e.insert(0, "Enter your Name: ")


def my_click():
    hello = "Hello" + e.get()
    my_label = Label(root, text="hello")
    my_label.pack()


myButton = Button(root, text="Click me!", command=my_click)
myButton.pack()

root.mainloop()
