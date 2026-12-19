# Name: KUMARI_NEHA
# Roll No: RU-25-10719
# Unit: 2
# Question: 2.2

operations = 0

def fib(n):
    if n <= 1:
        return n
    return fib(n-1) + fib(n-2)

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n-1)

def total(a):
    if not a:
        return 0
    return a[0] + total(a[1:])

def add(a, b=0):
    global operations
    operations += 1
    return a+b

print("1. Fibonacci")
print("2. Factorial")
print("3. List Sum")
print("4. Data Pipeline")
print("5. Function Arguments")

ch = input("Enter choice: ")

if ch == "1":
    n = int(input("Enter terms: "))
    print([fib(i) for i in range(n)])

elif ch == "2":
    n = int(input("Enter number: "))
    print("Factorial:", factorial(n))

elif ch == "3":
    a = list(map(int, input("Enter numbers: ").split()))
    print("Sum:", total(a))

elif ch == "4":
    a = list(map(int, input("Enter numbers: ").split()))

    clean = list(filter(lambda x: x >= 0, a))
    even = list(filter(lambda x: x % 2 == 0, clean))
    square = list(map(lambda x: x*x, even))

    print("Clean:", clean)
    print("Even:", even)
    print("Squares:", square)

elif ch == "5":
    print("Default argument:", add(5))
    print("Keyword argument:", add(b=10, a=5))
    print("Operations:", operations)