# Name: KUMARI_NEHA
# Roll No: RU-25-10719
# Unit: 2
# Question: 2.3

import math

history = []

while True:

    print("\n1.Addition")
    print("2.Subtraction")
    print("3.Multiplication")
    print("4.Division")
    print("5.Power")
    print("6.Square Root")
    print("7.Logarithm")
    print("8.Sin")
    print("9.Cos")
    print("10.History")
    print("11.Exit")

    ch = input("Enter choice: ")

    if ch == "11":
        break

    if ch == "10":
        print(history)
        continue

    try:
        if ch in ["1", "2", "3", "4", "5"]:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            if ch == "1":
                result = a+b
            elif ch == "2":
                result = a-b
            elif ch == "3":
                result = a*b
            elif ch == "4":
                result = a/b
            else:
                result = a**b

        elif ch in ["6", "7", "8", "9"]:
            a = float(input("Enter number: "))

            if ch == "6":
                if a < 0:
                    raise ValueError("Negative square root")
                result = math.sqrt(a)

            elif ch == "7":
                result = math.log(a)

            elif ch == "8":
                result = math.sin(math.radians(a))

            else:
                result = math.cos(math.radians(a))

        else:
            print("Invalid choice")
            continue

    except ValueError as e:
        print("Value Error:", e)

    except ZeroDivisionError:
        print("Cannot divide by zero")

    except OverflowError:
        print("Number too large")

    else:
        print("Result:", result)
        history.append(result)

    finally:
        print("Calculation completed")