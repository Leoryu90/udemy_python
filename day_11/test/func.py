import random

card = [11,2,3,4,5,6,7,8,9,10,10,10,10]

win = ["You win 😃", "Win with a Blackjack 😎"]
lose = ["You lose 😤", "Lose, opponent has Blackjack 😱"]


def play_game():
    
    my_card = random.choices(card,k=2)
    d_card = random.choices(card,k=2)

    my_current = sum(my_card)

    show_status(my_card, d_card)

    if my_current == 21:
        show_final(my_card, d_card)
        print(win[1])
        return

    ask_draw = input("Type 'y' to get another card, type 'n' to pass: ")

    if ask_draw == "y":
        my_card.append(random.choice(card))
        my_current = sum(my_card)
        show_status(my_card, d_card)

    
def show_status(my_card, d_card):
    print(f"Your cards: {my_card}, current score: {sum(my_card)}")
    print(f"Computer's first card: {d_card[0]}")

def show_final(my_card, d_card):
    print(f"Your final hand: {my_card}, final score: {sum(my_card)}")
    print(f"Computer's final hand: {d_card}, final score: {sum(d_card)}")