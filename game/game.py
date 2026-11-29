from .cards import create_deck, shuffle_deck
from prints.game import show_card, print_hand, print_title, print_turn_player, print_winner
from inputs.inputs import hit_or_stand
from validations.game import is_past_21
from .logic import calculate_hand_value


def hit(player: str, hand: list, deck: list):
    deal_card(hand, deck)
    show_card(player, hand[-1])
    return calculate_hand_value(hand)


def deal_cards(deck, player_hand, computer_hand):
    deal_card(player_hand, deck)
    deal_card(player_hand, deck)
    deal_card(computer_hand, deck)
    deal_card(computer_hand, deck)


def deal_card(hand, deck):
    card = deck.pop()
    hand.append(card)


def create_game():
    deck = create_deck()
    shuffle_deck(deck)
    player_hand = []
    computer_hand = []
    deal_cards(deck, player_hand, computer_hand)
    return deck, player_hand, computer_hand


def start_game():
    print_title()
    deck, player_hand, computer_hand = create_game()
    player_busted = players_turn(player_hand, deck)
    if not player_busted:
        computers_turn(computer_hand, deck)
    print_winner(player_hand, computer_hand)


def players_turn(player_hand: list, deck: list):
    print_turn_player("player")
    player_stand = False
    while not player_stand:
        print_hand("Player's", player_hand)
        user_choice = hit_or_stand()
        match user_choice:
            case "d":
                player_value = hit("Player", player_hand, deck)
                if is_past_21(player_value):
                    return True
            case "s":
                player_stand = True
    return False


def computers_turn(computer_hand: list, deck: list):
    print_turn_player("Computer")
    computer_value = calculate_hand_value(computer_hand)    
    while computer_value < 18:
        print_hand("Computer's", computer_hand)
        computer_value = hit("Computer", computer_hand, deck)
