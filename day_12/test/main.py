import random
from art import logo

print(logo)

# 게임 시작
print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100.")

answer = random.randint(1, 100)

# 난이도 입력

attempts = 0

Difficulty = input("Choose a difficulty. Type 'easy' or 'hard': ")

if Difficulty == "easy":
    attempts = 10
    print(f"You have {attempts} attempts remaining to guess the number.")
elif Difficulty == "hard":
    attempts = 5
    print(f"You have {attempts} attempts remaining to guess the number.")
else:
    print("Invalid difficulty level. Please choose 'easy' or 'hard'.")
    exit()


while attempts > 0:

    # 숫자 입력
    guess = int(input("Make a guess: "))

    if guess == answer:
        print(f"You got it! The answer was {answer}.")
        break

    elif guess > answer:
        print("Too high.")
        print("Guess again.")
    else:
        print("Too low.")
        print("Guess again.")
    
    attempts -= 1

    if attempts > 0:
        print(f"You have {attempts} attempts remaining to guess the number.")
    else:
        print("You've run out of guesses. Refresh the page to run again.")