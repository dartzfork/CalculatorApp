from tkinter import *

# Global expression string to store operations
expression = ""

def press(key):
    """Update the expression in the entry field when a button is pressed."""
    global expression
    expression += str(key)
    # Update the expression by using set method
    display.set(expression)

def equalpress():
    """Evaluate the final expression and display the result."""
    try:
        global expression
        # Evaluate the expression using the eval function
        result = str(eval(expression))
        display.set(result)
        # Reset the expression string for the next calculation
        expression = ""
    except ZeroDivisionError:
        display.set("Error: Division by zero")
        expression = ""
    except:
        # Handle other errors like invalid syntax
        display.set("Error")
        expression = ""

def clear():
    """Clear all entry fields."""
    global expression
    expression = ""
    display.set("")

if __name__ == "__main__":
    # Create the main window
    root = Tk()
    root.configure(background="light gray")
    root.title("Python GUI Calculator")
    root.geometry("280x200") # Width x Height

    # StringVar() is used to track changes to the text entry field
    display = StringVar()

    # Create the entry field (display screen)
    entry_field = Entry(root, textvariable=display, font=('Arial', 14), bd=5, insertwidth=4, bg="white", justify="right")
    entry_field.grid(columnspan=4, ipadx=40, ipady=5, pady=5) # Spans across 4 columns

    # Define button layout (text, command)
    buttons = [
        ('7', 2, 0), ('8', 2, 1), ('9', 2, 2), ('/', 2, 3),
        ('4', 3, 0), ('5', 3, 1), ('6', 3, 2), ('*', 3, 3),
        ('1', 4, 0), ('2', 4, 1), ('3', 4, 2), ('-', 4, 3),
        ('0', 5, 0), ('.', 5, 1), ('+', 5, 2), ('C', 5, 3),
        ('=', 6, 0)
    ]

    # Create and place buttons in the grid
    for (text, row, column) in buttons:
        if text == 'C':
            btn = Button(root, text=text, fg='black', bg='orange',
                         command=clear, height=1, width=7)
        elif text == '=':
            btn = Button(root, text=text, fg='black', bg='light blue',
                         command=equalpress, height=1, width=28) # Spans 4 columns
            btn.grid(row=row, column=column, columnspan=4, pady=5)
            continue
        else:
            btn = Button(root, text=text, fg='black', bg='white',
                         command=lambda key=text: press(key), height=1, width=7)
        
        btn.grid(row=row, column=column, pady=2, padx=2)

    # Start the GUI event loop
    root.mainloop()

