def collatz(n):
    count = 0
    while n != 1:
        print(n, end="→")
        if n % 2 == 0:  # even
            n = n // 2
        else:  # odd
            n=3*n+1
        count += 1
    print(1)
#always print the final 1
    print("Total steps:", count)

#Ask the user for a number

num = int(input("Enter a positive integer: "))

collatz(num)