import random

card = [11,2,3,4,5,6,7,8,9,10,10,10,10]

win = ["You win 😃", "Win with a Blackjack 😎"]
lose = ["You lose 😤", "Lose, opponent has Blackjack 😱"]


def fix_aces(hand):
    # 21을 넘고 11이 남아 있는 동안, 11을 하나씩 1로 바꿈
    while sum(hand) > 21 and 11 in hand:
        hand[hand.index(11)] = 1


def play_game():
    my_card = random.choices(card, k=2)
    d_card = random.choices(card, k=2)

    fix_aces(my_card)
    fix_aces(d_card)

    if sum(my_card) == 21:
        show_final(my_card, d_card)
        print(win[1])
        return

    show_status(my_card, d_card)

    ask_draw = input("Type 'y' to get another card, type 'n' to pass: ")

    while ask_draw == "y":
        my_card.append(random.choice(card))
        fix_aces(my_card)

        if sum(my_card) > 21:
            show_final(my_card, d_card)
            print(lose[0])
            return

        show_status(my_card, d_card)
        ask_draw = input("Type 'y' to get another card, type 'n' to pass: ")

    dealer_draw(d_card)
    check_winner(my_card, d_card)


def show_status(my_card, d_card):
    print(f"Your cards: {my_card}, current score: {sum(my_card)}")
    print(f"Computer's first card: {d_card[0]}")


def show_final(my_card, d_card):
    print(f"Your final hand: {my_card}, final score: {sum(my_card)}")
    print(f"Computer's final hand: {d_card}, final score: {sum(d_card)}")


def dealer_draw(d_card):
    while sum(d_card) < 17:
        d_card.append(random.choice(card))
        fix_aces(d_card)


def check_winner(my_card, d_card):
    my_score = sum(my_card)
    d_score = sum(d_card)

    show_final(my_card, d_card)

    if d_score > 21:
        print(win[0])
    elif my_score == d_score:
        print("Draw 🙃")
    elif my_score > d_score:
        print(win[0])
    else:
        print(lose[0])