from tkinter import *

# assignment 2
# quad solver

def solve():
    # grabbing inputs
    a_val = e1.get()
    b_val = e2.get()
    c_val = e3.get()

    # simple validation check
    if a_val == "" or b_val == "" or c_val == "":
        ans_label.config(text="fill all boxes pls")
        return

    # converting to numbers
    try:
        a = float(a_val)
        b = float(b_val)
        c = float(c_val)
    except:
        ans_label.config(text="numbers only!!")
        return

    # calculating the d part
    d = (b*b) - (4*a*c)

    if d > 0:
        # 2 real roots
        r1 = (-b + (d ** 0.5)) / (2 * a)
        r2 = (-b - (d ** 0.5)) / (2 * a)
        # rounding
        r1 = round(r1, 3)
        r2 = round(r2, 3)
        ans_label.config(text="Roots: " + str(r1) + " and " + str(r2))
    
    elif d == 0:
        # 1 root
        r = -b / (2*a)
        ans_label.config(text="One Root: " + str(round(r, 3)))
        
    else:
        # imaginary
        # just show complex message
        ans_label.config(text="Complex roots (No real solution)")

# setting up the window
window = Tk()
window.title("Math Solver")
window.geometry("400x300")

# placing widgets manually
l1 = Label(window, text="Enter A:")
l1.place(x=50, y=50)
e1 = Entry(window)
e1.place(x=120, y=50)

l2 = Label(window, text="Enter B:")
l2.place(x=50, y=90)
e2 = Entry(window)
e2.place(x=120, y=90)

l3 = Label(window, text="Enter C:")
l3.place(x=50, y=130)
e3 = Entry(window)
e3.place(x=120, y=130)

btn = Button(window, text="SOLVE", command=solve, bg="yellow")
btn.place(x=150, y=180)

# label for the answer
ans_label = Label(window, text="Answer will appear here", fg="blue")
ans_label.place(x=50, y=230)

window.mainloop()