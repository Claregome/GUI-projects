from tkinter import *

root = Tk()

root.title("Creating a label")

myLabel1 = Label(root, text="Hello world!")
myLabel2 = Label(root, text="My name is Sarah dove")
myLabel3 = Label(root, text="I go to dance")

myLabel1.grid(row=0, column=0)
myLabel2.grid(row=0, column=1)
myLabel3.grid(row=0, column=2)

def myClick():
    myLabel = Label(root, text="Look i clicked a button!")
    myLabel.pack()


myButton = Button(root, text="Click me!", command=myClick)
myButton.pack()
root.mainloop()
