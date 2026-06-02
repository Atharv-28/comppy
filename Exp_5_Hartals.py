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
        h = int(input(f"Enter hartal parameter for party {i + 1}: "))
        hartal_params.append(h)

    result = hartals(total_days, hartal_params)

    print("Total working days lost due to hartals:", result)


if __name__ == "__main__":
    main()
