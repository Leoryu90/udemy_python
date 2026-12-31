MENU = {
    "espresso": {
        "ingredients": {
            "water": 50, 
            "coffee": 18,
            },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200, 
            "milk": 150,
            "coffee": 24,
            },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    },
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100
}

money = 0

def check_resources():
    print(f"Water: {resources['water']}ml")
    print(f"Milk: {resources['milk']}ml")
    print(f"Coffee: {resources['coffee']}g")
    print(f"Money: {money}$")

def make_coffee(choice):
    ingredients = MENU[choice]["ingredients"]

    for name, amount in ingredients.items():
        resources[name] -= amount

def check_enough(choice):
    ingredients = MENU[choice]["ingredients"]
    
    for name, amount in ingredients.items():
        if resources[name] < amount:
            print(f"Sorry, there is not enough {name}.")
            return False
    return True

state = True

while state:
    choice = input("What would you like? (espresso/latte/cappuccino): ")

    if choice == "off":
        state = False
    elif choice == "report":
        check_resources()
        continue
    elif choice in MENU:
        if check_enough(choice):
            make_coffee(choice)
    else:
        print("Invalid choice. Please select espresso, latte, or cappuccino.")