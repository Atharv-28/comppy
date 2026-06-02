# ============================================================
# PROGRAM 6 : STACK'EM UP
# ============================================================

def build_deck():
    ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10",
             "Jack", "Queen", "King", "Ace"]
    suits = ["Clubs", "Diamonds", "Hearts", "Spades"]
    return [f"{r} of {s}" for r in ranks for s in suits]

def apply_shuffle(deck, shuffle):
    return [deck[shuffle[i] - 1] for i in range(52)]

def main():
    t = int(input("Enter number of test cases: "))

    for case in range(t):
        n = int(input("Enter number of shuffle definitions: "))

        shuffles = []
        for _ in range(n):
            shuffle = list(map(int, input().split()))
            shuffles.append(shuffle)

        sequence = []

        while True:
            try:
                line = input().strip()
                if line == "":
                    break
                sequence.append(int(line) - 1)
            except EOFError:
                break

        deck = build_deck()

        for idx in sequence:
            deck = apply_shuffle(deck, shuffles[idx])

        print(f"\n=== Test Case {case+1} Result (first 10 cards) ===")
        for card in deck[:10]:
            print(card)

        if case != t - 1:
            print()

if __name__ == "__main__":
    main()


# ============================================================
# PROGRAM 7 : YAHTZEE
# ============================================================

from collections import Counter

def yahtzee_score(dice):
    dice.sort()
    count = Counter(dice)
    values = list(count.values())
    total = sum(dice)

    if 5 in values:
        return 50

    if 4 in values:
        return total

    if sorted(values) == [2, 3]:
        return 25

    unique = sorted(set(dice))
    small_straights = [{1, 2, 3, 4}, {2, 3, 4, 5}, {3, 4, 5, 6}]

    if any(st.issubset(unique) for st in small_straights):
        return 30

    if unique == list(range(min(dice), max(dice) + 1)):
        return 40

    if 3 in values:
        return total

    return total

def main():
    print("Enter 5 dice values (1 to 6):")
    dice = list(map(int, input().split()))

    if len(dice) != 5:
        print("Invalid input! Enter exactly 5 numbers.")
        return

    score = yahtzee_score(dice)

    print("Dice:", dice)
    print("Score:", score)

if __name__ == "__main__":
    main()


# ============================================================
# PROGRAM 8 : CRYPT KICKER
# ============================================================

def decrypt(text, mapping):
    result = ""

    for ch in text:
        if 'A' <= ch <= 'Z':
            result += mapping[ch]
        else:
            result += ch

    return result

def main():
    print("Enter cipher mapping (26 letters for A-Z):")

    cipher = input().strip()

    mapping = {}

    for i in range(26):
        mapping[chr(ord('A') + i)] = cipher[i]

    reverse_mapping = {v: k for k, v in mapping.items()}

    print("Enter encrypted text:")
    text = input()

    decrypted = ""

    for ch in text:
        if ch in reverse_mapping:
            decrypted += reverse_mapping[ch]
        else:
            decrypted += ch

    print("\nDecrypted Text:")
    print(decrypted)

if __name__ == "__main__":
    main()


# ============================================================
# PROGRAM 9 : CONTEST SCOREBOARD
# ============================================================

from collections import defaultdict

def process_contest(logs):
    teams = {}

    for team, prob, time, result in logs:

        if team not in teams:
            teams[team] = {
                "solved": set(),
                "penalty": defaultdict(int),
                "wrong": defaultdict(int)
            }

        data = teams[team]

        if prob in data["solved"]:
            continue

        if result == "C":
            data["solved"].add(prob)
            data["penalty"][prob] = time + data["wrong"][prob] * 20

        elif result == "I":
            data["wrong"][prob] += 1

    scoreboard = []

    for team in teams:
        solved_count = len(teams[team]["solved"])
        penalty_time = sum(teams[team]["penalty"].values())
        scoreboard.append((-solved_count, penalty_time, team))

    scoreboard.sort()
    return scoreboard

def main():
    print("Enter submissions (team problem time result). Type END to stop:")

    logs = []

    while True:
        line = input().strip()

        if line == "END":
            break

        parts = line.split()

        team = int(parts[0])
        problem = int(parts[1])
        time = int(parts[2])
        result = parts[3]

        logs.append((team, problem, time, result))

    result = process_contest(logs)

    print("\nFinal Ranking:")

    rank = 1

    for solved, penalty, team in result:
        print(f"{rank}. Team {team} | Solved: {-solved} | Penalty: {penalty}")
        rank += 1

if __name__ == "__main__":
    main()


# ============================================================
# PROGRAM 10 : ERDOS NUMBERS
# ============================================================

from collections import defaultdict, deque

def compute_erdos(papers):
    graph = defaultdict(set)

    for authors in papers:
        for i in range(len(authors)):
            for j in range(i + 1, len(authors)):
                a = authors[i]
                b = authors[j]

                graph[a].add(b)
                graph[b].add(a)

    start = "Erdos, P."

    distance = {start: 0}
    queue = deque([start])

    while queue:
        current = queue.popleft()

        for neighbor in graph[current]:
            if neighbor not in distance:
                distance[neighbor] = distance[current] + 1
                queue.append(neighbor)

    return distance, graph

def main():
    print("Enter number of papers:")
    n = int(input())

    papers = []

    print("Enter each paper authors (comma + space separated):")

    for _ in range(n):
        line = input().strip()

        line = line.replace("Erdos, P.", "Erdos_P")

        authors = [a.strip().replace("Erdos_P", "Erdos, P.")
                   for a in line.split(", ")
                   if a.strip()]

        papers.append(authors)

    erdos_numbers, graph = compute_erdos(papers)

    all_authors = set(graph.keys())

    print("\nErdős Numbers:")

    for author in sorted(all_authors):
        if author in erdos_numbers:
            print(f"{author} : {erdos_numbers[author]}")
        else:
            print(f"{author} : infinity")

if __name__ == "__main__":
    main()


# ============================================================
# PROGRAM 12 : COMMON PERMUTATION
# ============================================================

from collections import Counter

def common_permutation(s1, s2):
    freq1 = Counter(s1)
    freq2 = Counter(s2)

    result = []

    for ch in s2:
        if ch in freq1:
            min_count = min(freq1[ch], freq2[ch])

            if min_count > 0:
                result.append(ch * min_count)

                freq1[ch] -= min_count
                freq2[ch] -= min_count

    return "".join(result)

def main():
    print("Enter first string:")
    s1 = input().strip()

    print("Enter second string:")
    s2 = input().strip()

    result = common_permutation(s1, s2)

    print("\nCommon Permutation:")
    print(result)

if __name__ == "__main__":
    main()


# ============================================================
# PROGRAM 13 : WHERE'S WALDORF
# ============================================================

directions = [
    (-1, -1), (-1, 0), (-1, 1),
    (0, -1), (0, 1),
    (1, -1), (1, 0), (1, 1)
]

def check(grid, word, r, c, dr, dc, rows, cols):
    for i in range(len(word)):
        nr = r + dr * i
        nc = c + dc * i

        if nr < 0 or nc < 0 or nr >= rows or nc >= cols:
            return False

        if grid[nr][nc] != word[i]:
            return False

    return True

def find_word(grid, word):
    rows = len(grid)
    cols = len(grid[0])

    word = word.lower()

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == word[0]:
                for dr, dc in directions:
                    if check(grid, word, r, c, dr, dc, rows, cols):
                        return (r + 1, c + 1)

    return (-1, -1)

def main():
    print("Enter rows and cols:")
    r, c = map(int, input().split())

    print("Enter grid:")

    grid = []

    for _ in range(r):
        grid.append(input().strip().lower())

    print("Enter word:")
    word = input().strip().lower()

    result = find_word(grid, word)

    print("\nFound at:")
    print(result)

if __name__ == "__main__":
    main()


# ============================================================
# PROGRAM 14 : FILE FRAGMENTATION
# ============================================================

from collections import Counter

def reconstruct_file(fragments):
    possible = []
    n = len(fragments)

    for i in range(n):
        for j in range(n):
            if i != j:
                possible.append(fragments[i] + fragments[j])

    count = Counter(possible)

    result = count.most_common(1)[0][0]

    return result

def main():
    print("Enter number of fragments:")
    n = int(input())

    fragments = []

    print("Enter fragments:")

    for _ in range(n):
        fragments.append(input().strip())

    result = reconstruct_file(fragments)

    print("\nReconstructed File:")
    print(result)

if __name__ == "__main__":
    main()


# ============================================================
# PROGRAM 15 : DOUBLETS
# ============================================================

from collections import deque

def one_letter_diff(word1, word2):
    count = 0

    for a, b in zip(word1, word2):
        if a != b:
            count += 1

    return count == 1

def doublets(dictionary, start, end):
    queue = deque([[start]])
    visited = set([start])

    while queue:
        path = queue.popleft()
        word = path[-1]

        if word == end:
            return path

        for next_word in dictionary:
            if (next_word not in visited and
                len(next_word) == len(word) and
                one_letter_diff(word, next_word)):

                visited.add(next_word)

                new_path = list(path)
                new_path.append(next_word)

                queue.append(new_path)

    return None

def main():
    dictionary = {
        "cold", "cord", "card",
        "ward", "warm"
    }

    print("Enter start word:")
    start = input().strip()

    print("Enter end word:")
    end = input().strip()

    result = doublets(dictionary, start, end)

    print("\nTransformation Sequence:")

    if result:
        for word in result:
            print(word)
    else:
        print("No transformation possible")

if __name__ == "__main__":
    main()


# ============================================================
# EXPERIMENT 5 : HARTALS
# ============================================================

def hartals(days, params):
    lost_days = set()

    for h in params:
        for d in range(h, days + 1, h):
            if d % 7 not in (6, 0):
                lost_days.add(d)

    return len(lost_days)

def main():
    total_days = int(input("Enter total number of days: "))
    parties = int(input("Enter number of political parties: "))

    hartal_params = []

    for i in range(parties):
        h = int(input(f"Enter hartal parameter for party {i+1}: "))
        hartal_params.append(h)

    result = hartals(total_days, hartal_params)

    print("Total working days lost due to hartals:", result)

if __name__ == "__main__":
    main()


# ============================================================
# EXPERIMENT 11 : DECODE TEXT
# ============================================================

def decode_text(text):
    keyboard = "`1234567890-=QWERTYUIOP[]\\ASDFGHJKL;'ZXCVBNM,./"

    result = ""

    for ch in text:
        if ch == " ":
            result += " "
        else:
            ch = ch.upper()

            index = keyboard.find(ch)

            if index > 0:
                result += keyboard[index - 1]
            else:
                result += ch

    return result

def main():
    text = input("Enter the encoded text: ")
    print("Decoded text:", decode_text(text))

if __name__ == "__main__":
    main()