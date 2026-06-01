from tkinter import *

window = Tk()

window.title("Simple Interest Calculator")
window.geometry("400x400")

def calculate():
    p = int(entry1.get())
    r = int(entry2.get())
    t = int(entry3.get())

    si = (p * r * t) / 100

    result.config(text="Simple Interest = " + str(si))

Label(window, text="Principal Amount").pack(pady=5)
entry1 = Entry(window)
entry1.pack()

Label(window, text="Rate of Interest").pack(pady=5)
entry2 = Entry(window)
entry2.pack()

Label(window, text="Time(months)").pack(pady=5)
entry3 = Entry(window)
entry3.pack()

Button(window, text="Calculate", command=calculate).pack(pady=10)

result = Label(window, text="")
result.pack()

window.mainloop()