import random

card = [11,2,3,4,5,6,7,8,9,10,10,10,10]

win = ["You win 😃", "Win with a Blackjack 😎"]
lose = ["You lose 😤", "Lose, opponent has Blackjack 😱"]


def play_game():
    
    my_card = random.choices(card,k=2)
    d_card = random.choices(card,k=2)

    your_final = f"Your final hand: {my_card}, final score: {my_current}"
    computer_final = f"Computer's final hand: {d_card}, final score: {sum(d_card)}"

    my_current = sum(my_card)

    print(f"Your cards: {my_card}, current score: {my_current}")
    print(f"Computer's first card: {d_card[1]}")

    if my_current == 21:
        print(your_final)
        print(computer_final)
        print(win[1])

    ask_draw = input("Type 'y' to get another card, type 'n' to pass: ")

    if ask_draw == "y":
        my_card.append(random.choice(card))
        my_current = sum(my_card)