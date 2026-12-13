from tkinter import *

root = Tk()
root.geometry("300x400+600+300")
root.title("Clicker")

count = 0
def addCount():
    global count
    count += 1
    txt.config(text=count)



txt = Label(text="0", font=('Arial', 50, 'bold'), fg='indigo')
txt.pack(pady=20)

btn = Button(text="Click Me", font=('Arial', 20, 'bold'), fg='indigo', bg='gold', width=10, height=2, command=addCount)
btn.pack(pady=30)

root.mainloop()