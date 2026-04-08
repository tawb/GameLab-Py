import cap
import random

cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
print(cap.logo)

def sum_cards(card_list):
    total = 0
    for card in card_list:
        total += card
    return total

def add_card(card_list):
    card_list.append(cards[random.randint(0, len(cards)-1)])
    if card_list[-1] == 11 and sum_cards(card_list) > 21:
        card_list[-1] = 1

def check_winner(player_cards, computer_cards):
    player_sum = sum_cards(player_cards)
    computer_sum = sum_cards(computer_cards)
    if player_sum > 21:
        return -1
    elif computer_sum > 21 or player_sum > computer_sum:
        return 1
    elif player_sum == computer_sum:
        return 0
    else:
        return -1

play = 'y'
while play == 'y':
    player_cards = []
    computer_cards = []
    
    play = input("Do you want to play a game of BlackJack? Type 'y' or 'n': ")
    if play != 'y':
        break
    
    add_card(player_cards)
    add_card(player_cards)
    add_card(computer_cards)
    
    print(f"Your cards: {player_cards}")
    print(f"Computer's first card: {computer_cards[0]}")
    ##strugeled to do this part 
    while sum_cards(player_cards) < 21:
        cont = input("Type 'y' to get another card, Type 'n' to pass: ")
        if cont == 'y':
            add_card(player_cards)
            print(f"Your cards: {player_cards}")
        else:
            break
    
    while sum_cards(computer_cards) < 17:
        add_card(computer_cards)
    
    player_sum = sum_cards(player_cards)
    computer_sum = sum_cards(computer_cards)
    
    print(f"Your final hand: {player_cards}, final score: {player_sum}")
    print(f"Computer's final hand: {computer_cards}, final score: {computer_sum}")
    
    result = check_winner(player_cards, computer_cards)
    if result == 1:
        print("You WIN!")
    elif result == 0:
        print("It's a DRAW!")
    else:
        print("You LOST!")
