import tkinter

button_values = [
    ["AC", "+/-", "%", "÷"], 
    ["7", "8", "9", "×"], 
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="]
]

right_symbols = ["÷", "×", "-", "+", "="]
top_symbols = ["AC", "+/-", "%"]

row_count = len(button_values)
column_count = len(button_values [0]) #4

color_light_gray = "#9B9B8F"
color_black = "#1C1C1C"
color_dark_gray = "#505050"
color_orange = "#FF9500"
color_white = "#FFFFFF"


def remove_zero_decimal(num):
    try:
        num = float(num)
    except (TypeError, ValueError):
        return str(num)
    if num % 1 == 0:
        num = int(num)
    return str(num)


#windowsetup
window = tkinter.Tk() #create the window
window.title("Calculator")
window.resizable(False, False) #disable window resizing

frame = tkinter.Frame(window)
Label = tkinter.Label(frame, text="0", font=("Arial", 45), bg=color_black, 
                      fg=color_white, anchor="e", width=column_count)


Label.grid(row=0, column=0, columnspan=column_count, sticky="we")

for row in range(row_count):
    for column in range(column_count):
        value = button_values[row][column]
        button = tkinter.Button(frame, text=value, font=("Arial", 30),
                                width=column_count-1, height=1,
                                command=lambda value=value: button_clicked(value))
        if value in top_symbols:
            button.config(fg=color_black, bg=color_light_gray)
        elif value in right_symbols:
            button.config(fg=color_white, bg=color_orange)
        else:
            button.config(fg=color_white, bg=color_dark_gray)
        button.grid(row=row+1, column=column)
frame.pack()

def button_clicked(value):
    global Label, A, B, operator

    if value in right_symbols:
        if value == "=":
            if A is not None and operator is not None:
                B = Label["text"]

                numA = float(A)
                numB = float(B)

                if operator == "+":
                    result = numA + numB
                elif operator == "-":
                    result = numA - numB
                elif operator == "×":
                    result = numA * numB
                elif operator == "÷":
                    if numB == 0:
                        Label["text"] = "Error"
                        A = None
                        B = None
                        operator = None
                        return
                    result = numA / numB

                Label["text"] = remove_zero_decimal(result)
                A = Label["text"]
                B = None
                operator = None

        elif value in "+-×÷":
            if operator is None:
                A = Label["text"]
                Label["text"] = "0"
                B = "0"
                operator = value

    elif value in top_symbols:
        if value == "AC":
            clear_all()
        elif value == "+/-":
            if Label["text"] != "0":
                number = float(Label["text"]) * -1
                Label["text"] = remove_zero_decimal(number)
        elif value == "%":
            if Label["text"] != "0":
                number = float(Label["text"]) / 100
                Label["text"] = remove_zero_decimal(number)

    else:
        if value == ".":
            if "." not in Label["text"]:
                if Label["text"] == "0":
                    Label["text"] = "0."
                else:
                    Label["text"] += "."
        elif value in "0123456789":
            if Label["text"] == "0":
                Label["text"] = value
            else:
                Label["text"] += value


#A+B, A^B, A* B, A/B
A = "0"
operator = None
B = None


def clear_all():
    global A, B, operator
    A = "0"
    B = None
    operator = None
    Label["text"] = "0"
    
#center the window
window.update() #update window with new size dimensions 
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

window_x = int((screen_width/2) - (window_width/2))
window_y = int((screen_height/2) - (window_height/2))

# format "(width)x(height)+(x)+(y)"
window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")
window.mainloop()