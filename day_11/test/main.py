from art import logo
from func import play_game

game_state = True

while(game_state):

    ask_play = input("Do you want to play a game of Blackjack? Type 'y' or 'n': ")

    if ask_play == "n":
        game_state = False
        print("Thank you for play")
    else:
        print(logo)
        play_game()