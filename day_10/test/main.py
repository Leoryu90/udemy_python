from art import logo
from func import add, subtract, multiply, divide

FIRST_NUMBER = "What's the first number?: "
PICK_OPERATION = "+\n-\n*\n/\nPick an operation: "
NEXT_NUMBER = "What's the next number?: "
CONTINUE = "Type 'y' to continue calculating with {}, or type 'n' to start a new calculation: "

operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}

while True:
    print(logo)
    first_num = float(input(FIRST_NUMBER))

    while True:
        operation = input(PICK_OPERATION)
        if operation not in operations:
            print("Please check the input values.")
            continue

        next_num = float(input(NEXT_NUMBER))
        result = operations[operation](first_num, next_num)

        print(f"{first_num} {operation} {next_num} = {result}")

        choice = input(CONTINUE.format(result))
        if choice == "y":
            first_num = result
        else:
            break
