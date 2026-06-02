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
