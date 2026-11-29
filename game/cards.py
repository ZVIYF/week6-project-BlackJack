from random import shuffle


def create_deck():
    deck = []
    for _ in range(4):
        for i in range(2, 11):
            deck.append(i)
        for card in ["A", "J", "Q", "K"]:
            deck.append(card)
    return deck


def shuffle_deck(deck):
    shuffle(deck)