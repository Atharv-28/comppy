from collections import Counter
# Card values
values = {
'2': 2, '3': 3, '4': 4, '5': 5,
'6': 6, '7': 7, '8': 8, '9': 9,
'T': 10, 'J': 11, 'Q': 12,
'K': 13, 'A': 14
}

# Function to evaluate hand
def evaluate_hand(hand):
    ranks = sorted([values[card[0]] for card in hand], reverse=True)
    suits = [card[1] for card in hand]

    rank_count = Counter(ranks)
    counts = sorted(rank_count.values(), reverse=True)

    is_flush = len(set(suits)) == 1
    is_straight = ranks == list(range(ranks[0], ranks[0]-5, -1))

# Determine hand rank
    if is_straight and is_flush:
        return (8, ranks)
    elif counts == [4, 1]:
        return (7, ranks)
    elif counts == [3, 2]:
        return (6, ranks)
    elif is_flush:
        return (5, ranks)
    elif is_straight:
        return (4, ranks)
    elif counts == [3, 1, 1]:
        return (3, ranks)
    elif counts == [2, 2, 1]:
        return (2, ranks)
    elif counts == [2, 1, 1, 1]:
        return (1, ranks)
    else:
        return (0, ranks)

# Compare hands
def compare_hands(hand1, hand2):
    score1 = evaluate_hand(hand1)
    score2 = evaluate_hand(hand2)

    if score1 > score2:
        return "Hand 1 wins!"
    elif score2 > score1:
        return "Hand 2 wins!"
    else:
        return "It's a tie!"

# Example hands
hand1 = ['AH', 'KH', 'QH', 'JH', 'TH'] # Royal Flush

hand2 = ['9C', '9D', '9H', '9S', '2D'] # Four of a Kind

print("Hand 1:", hand1)
print("Hand 2:", hand2)

result = compare_hands(hand1, hand2)
print(result)