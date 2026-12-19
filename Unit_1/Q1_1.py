# Name: KUMARI_NEHA
# Roll No: RU-25-10719
# Unit: 1
# Question: 1.1

import math

while True:
    print("\n1. Prime Factors and Prime Check")
    print("2. Armstrong and Palindrome")
    print("3. GCD and LCM")
    print("4. Numeric Pyramid")
    print("5. Exit")

    ch = input("Enter choice: ")

    if ch == "1":
        try:
            n = int(input("Enter number: "))
            if n <= 0:
                print("Enter positive number")
                continue

            factors = []
            x = n
            d = 2

            while d * d <= x:
                while x % d == 0:
                    factors.append(d)
                    x //= d
                d += 1

            if x > 1:
                factors.append(x)

            print("Prime:", len(factors) == 1 and factors[0] == n)
            print("Prime factors:", factors)

        except ValueError:
            print("Invalid input")

    elif ch == "2":
        n = int(input("Enter number: "))
        s = str(n)

        arm = sum(int(i) ** len(s) for i in s) == n

        print("Armstrong:", arm)
        print("Palindrome:", s == s[::-1])

    elif ch == "3":
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        g = math.gcd(a, b)
        l = abs(a * b) // g if g else 0

        print("GCD:", g)
        print("LCM:", l)

    elif ch == "4":
        rows = int(input("Enter rows: "))

        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif ch == "5":
        break

    else:
        print("Invalid choice")
        continue