from game.logic import calculate_hand_value, calculate_winner


def print_title():
    print("=== Blackjack ===")


def print_turn_player(player: str):
    print(f"{player} turn")


def show_card(player: str, card):
    print(f"{player}'s draws: {card}")


def print_hand(player: str, hand: list):
    print(f"{player} hand: ", end = "")
    for i, card in enumerate(hand):
        print(card, end=f"{", " if i + 1 != len(hand) else ""}")
    print(f" | Total: {calculate_hand_value(hand)}")


def print_winner(player_hand, computer_hand):
    print(f"Final score: You {calculate_hand_value(player_hand)} | Computer {calculate_hand_value(computer_hand)}")
    print(calculate_winner(player_hand, computer_hand))