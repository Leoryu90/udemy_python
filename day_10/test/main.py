from art import logo
from func import add, subtract, multiply, divide

status = True

FIRST_NUMBER = "What's the first number?: "
PICK_OPERATION = "+\n-\n*\n/\nPick an operation: "
NEXT_NUMBER = "What's the next number?: "
CONTINUE = "Type 'y' to continue calculating with {}, or type 'n' to start a new calculation: "


first_num = float(input(FIRST_NUMBER))

while status:

    print(logo)

    result = 0

    operation = input(PICK_OPERATION)
    next_num = float(input(NEXT_NUMBER))
    continue_state = ""

    if operation == "+":
        result = add(first_num, next_num)
    elif operation == "-":
        result = subtract(first_num, next_num)
    elif operation == "*":
        result = multiply(first_num, next_num)
    elif operation == "/":
        result = divide(first_num, next_num)
    else:
        print("Please check the input values.")
        continue

    print(f"{first_num} {operation} {next_num} = {result}")

    continue_state = input(CONTINUE)

    if continue_state == "y":
        first_num = result
        continue
    else:
        break