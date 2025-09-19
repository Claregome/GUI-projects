import tkinter as tk

from tkinter import ttk

root = tk.Tk()

root.geometry('300x200')

root.title('Days of the Week')

days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']

label = ttk.Label(root, text='Select a day of the week:')

label.pack(pady=10)

combo_box = ttk.Combobox(root, values=days)

combo_box.pack()

root.mainloop()