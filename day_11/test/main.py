from art import logo
import random

card = [11,2,3,4,5,6,7,8,9,10,10,10,10]

def blackjack():
    print(logo)
    
    ask_play = input("Do you want to play a game of Blackjack? Type 'y' or 'n': ")


    my_card = random.choices(card,k=2)
    d_carf = random.choices(card,k=2)

# your_cards = f"Your cards: {}, current score: {}"
# computer_first_card = f"Computer's first card: {}"
# ask_draw = "Type 'y' to get another card, type 'n' to pass: "

# your_final = f"Your final hand: {}, final score: {}"
# computer_final = f"Computer's final hand: {}, final score: {}"

# win = "You win 😃"
# lose = "You lose 😤"

blackjack()