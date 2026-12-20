import random

card = [11,2,3,4,5,6,7,8,9,10,10,10,10]

def play_game():
    
    my_card = random.choices(card,k=2)
    d_card = random.choices(card,k=2)

    print(f"Your cards: {}, current score: {}")

# computer_first_card = f"Computer's first card: {}"
# ask_draw = "Type 'y' to get another card, type 'n' to pass: "

# your_final = f"Your final hand: {}, final score: {}"
# computer_final = f"Computer's final hand: {}, final score: {}"

# win = "You win 😃"
# lose = "You lose 😤"