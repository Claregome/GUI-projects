from tkinter import *

root = Tk()
root.geometry("400x300")
root.title("Login Form")

# Create Labels
Label(root, text="Username").place(x=50, y=100)
Label(root, text="Password").place(x=50, y=140)

# Create Entry Fields
Entry(root).place(x=150, y=100)
Entry(root, show="*").place(x=150, y=140)

# Create Login Button
Button(root, text="Login", bg="blue", fg="white").place(x=150, y=180)

root.mainloop()
