from validations.game import is_past_21


def calculate_hand_value(hand: list)-> int:
    ace = False
    total = 0
    for card in hand:
        if card == "A":
            ace = True
            total += 1
        elif card in ["Q", "J", "K"]:
            total += 10
        else:
            total += card
    if ace:
        if not is_past_21(total + 10):
            return total + 10
    return total


def calculate_winner(player_hand, computer_hand):
    player_value = calculate_hand_value(player_hand)
    computer_value = calculate_hand_value(computer_hand)
    if player_value > 21:
        return "computer wins!"
    if computer_value > 21:
        return "Player wins!"
    if player_value == computer_value:
        return "It's a tie!"
    if player_value > computer_value:
        return "Player wins!"
    return "computer wins!"