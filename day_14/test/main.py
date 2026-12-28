import random

from art import logo, vs
from game_data import data

game_state = True

while game_state:
    score = 0

    print(logo)

    compare_a = random.choice(data)
    against_b = random.choice(data)

    print(f"Compare A: {compare_a['name']}, a {compare_a['description']}, from {compare_a['country']}.")
    print(vs)
    print(f"Against B: {against_b['name']}, a {against_b['description']}, from {against_b['country']}.")

    answer = input("Who has more followers? Type 'A' or 'B': ").lower()

    if answer == 'a':
        if compare_a['follower_count'] > against_b['follower_count']:
            score += 1
            print(f"You're right! Current score: {score}.")
        else:
            game_state = False
            print(f"Sorry, that's wrong. Final score: {score}")
    elif answer == 'b':
        if against_b['follower_count'] > compare_a['follower_count']:
            score += 1
            print(f"You're right! Current score: {score}.")
        else:
            game_state = False
            print(f"Sorry, that's wrong. Final score: {score}")
