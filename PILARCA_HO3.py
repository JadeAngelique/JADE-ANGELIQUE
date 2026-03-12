import tkinter as paul

window = paul.Tk()
window.title("Jade Angelique's Calculator")
window.geometry("300x300")
window.resizable(True, True)
window.configure(bg='lightblue')

label = paul.Label(window, text="Simple Calculator", font=('times new roman', 15, 'bold'), fg="#CB3F54", bg='lightblue', anchor='center')
label.grid(row=0, column=0, columnspan=4, padx=20, pady=15)

label1 = paul.Label(window, text="Enter a number:", font=('times new roman', 12), fg="#CB3F54", bg='lightblue')
label1.grid(row=1, column=0, padx=10, pady=8)

entry1 = paul.Entry(window, font=('times new roman', 12), width=15)
entry1.grid(row=1, column=1, padx=10, pady=8)

label2 = paul.Label(window, text="Enter a number:", font=('times new roman', 12), fg="#CB3F54", bg='lightblue')
label2.grid(row=2, column=0, padx=10, pady=8)

entry2 = paul.Entry(window, font=('times new roman', 12), width=15)
entry2.grid(row=2, column=1, padx=10, pady=8)

def add():
    num1 = float(entry1.get())
    num2 = float(entry2.get())
    result = num1 + num2
    label.config(text=f"The sum of {num1:g} and {num2:g} is {result:g}.")

def subtract():
    num1 = float(entry1.get())
    num2 = float(entry2.get())
    result = num1 - num2
    label.config(text=f"The difference of {num1:g} and {num2:g} is {result:g}.")

def multiply():
    num1 = float(entry1.get())
    num2 = float(entry2.get())
    result = num1 * num2
    label.config(text=f"The product of {num1:g} and {num2:g} is {result:g}.")

def divide():
    num1 = float(entry1.get())
    num2 = float(entry2.get())
    if num2 == 0:
        label.config(text="Error")
        return
    result = num1 / num2
    label.config(text=f"The quotient of {num1:g} and {num2:g} is {result:g}.")

add_button = paul.Button(window, text="ADD", command=add, font=('times new roman', 12), width=10)
add_button.grid(row=3, column=0, padx=15, pady=15)

subtract_button = paul.Button(window, text="SUBTRACT", command=subtract, font=('times new roman', 12), width=10)
subtract_button.grid(row=3, column=1, padx=15, pady=15)

multiply_button = paul.Button(window, text="MULTIPLY", command=multiply, font=('times new roman', 12), width=10)
multiply_button.grid(row=4, column=0, padx=15, pady=10)

divide_button = paul.Button(window, text="DIVIDE", command=divide, font=('times new roman', 12), width=10)
divide_button.grid(row=4, column=1, padx=15, pady=10)

window.mainloop()