n = int(input("Enter number of students: "))

expenses = []

for i in range(n):
    amount = float(input(f"Enter expense of student {i + 1}: "))
    expenses.append(amount)

total = sum(expenses)
average = total / n
exchange = 0

print("\nSettlement details:")

for i, amount in enumerate(expenses, start=1):
    diff = round(amount - average, 2)
    if diff < 0:
        print(f"Student {i} should pay Rs {abs(diff)}")
        exchange += abs(diff)

    elif diff > 0:
        print(f"Student {i} should receive Rs {diff}")

    else:
        print(f"Student {i} is settled.")

print("\nMinimum amount to be exchanged: Rs", round(exchange, 2))