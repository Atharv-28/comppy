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
