import os
from art import logo

print(logo)

result = {}

state = True

def winner():
    final_winner = max(result, key=result.get)
    print(f"The winner is {final_winner} with a bid of {result[final_winner]}")

while state:
    name = input("What is your name?: ")
    bid = int(input("What is your bid?: $"))
    other_bidders = input("Are there any other bidders? Type 'yes' or 'no'.\n").lower()

    # yes/no가 아니면 이 질문만 다시 묻기
    while other_bidders not in ["yes", "no"]:
        print("정확한 값을 입력하세요.")
        other_bidders = input("Are there any other bidders? Type 'yes' or 'no'.\n").lower()

    result[name] = bid

    if other_bidders == "no":
        state = False
        winner()
    else:
        os.system("cls" if os.name == "nt" else "clear")