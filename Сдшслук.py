from tkinter import *

root = Tk()
root.geometry("300x450+600+300")
root.title("Clicker")

START_TIME = 60
count = 0
time_left = START_TIME
timer_id = None


def add_count():
    global count
    if time_left > 0:
        count += 1
        txt.config(text=count)


def update_timer():
    global time_left, timer_id
    if time_left > 0:
        time_left -= 1
        timer_lbl.config(text=f"Час: {time_left} с")
        timer_id = root.after(1000, update_timer)
    else:
        btn.config(state=DISABLED)
        timer_lbl.config(text="Час вийшов!", fg="crimson")


def restart_game():
    global count, time_left, timer_id
    if timer_id is not None:
        root.after_cancel(timer_id)
    count = 0
    time_left = START_TIME
    txt.config(text=count)
    timer_lbl.config(text=f"Час: {time_left} с", fg="firebrick")
    btn.config(state=NORMAL)
    timer_id = root.after(1000, update_timer)


timer_lbl = Label(root, text=f"Час: {time_left} с", font=("Arial", 18, "bold"), fg="firebrick")
timer_lbl.pack(pady=(20, 5))

txt = Label(root, text="0", font=("Arial", 50, "bold"), fg="indigo")
txt.pack(pady=15)

btn = Button(
    root,
    text="Click Me",
    font=("Arial", 20, "bold"),
    fg="indigo",
    bg="gold",
    width=10,
    height=2,
    command=add_count,
)
btn.pack(pady=20)

restart_btn = Button(
    root,
    text="Restart",
    font=("Arial", 14, "bold"),
    command=restart_game,
)
restart_btn.pack(pady=5)

timer_id = root.after(1000, update_timer)
root.mainloop()