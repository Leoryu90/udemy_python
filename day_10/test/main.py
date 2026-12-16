from art import logo
from func import add, subtract, multiply, divide

print(logo)

status = True

FIRST_NUMBER = "What's the first number?: "
PICK_OPERATION = "+\n-\n*\n/\nPick an operation: "
NEXT_NUMBER = "What's the next number?: "
CONTINUE = "Type 'y' to continue calculating with {}, or type 'n' to start a new calculation: "

while status:

    print(FIRST_NUMBER)