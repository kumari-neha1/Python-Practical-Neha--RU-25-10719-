# Name: KUMARI_NEHA
# Roll No: RU-25-10719
# Unit: 3
# Question: 3.1

class BankAccount:

    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, acc, balance):
        self._account_no = acc
        self.__balance = balance
        self.history = []

        BankAccount.total_accounts += 1

    @staticmethod
    def validate(acc):
        return acc.isdigit() and 6 <= len(acc) <= 12

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.history.append("Deposit")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            self.history.append("Withdrawal")
        else:
            print("Insufficient balance")

    def transfer(self, other, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            other.__balance += amount
            self.history.append("Transfer")
            other.history.append("Received transfer")
        else:
            print("Transfer failed")

    def display(self):
        print("Account:", self._account_no)
        print("Balance:", self.__balance)
        print("History:", self.history)

    @classmethod
    def update_rate(cls, rate):
        cls.interest_rate = rate


accounts = {}

while True:

    print("\n1.Create Account")
    print("2.Deposit")
    print("3.Withdraw")
    print("4.Transfer")
    print("5.Display")
    print("6.Update Interest Rate")
    print("7.Exit")

    ch = input("Choice: ")

    if ch == "1":
        acc = input("Account number: ")

        if BankAccount.validate(acc) and acc not in accounts:
            balance = float(input("Opening balance: "))
            accounts[acc] = BankAccount(acc, balance)
        else:
            print("Invalid or existing account")

    elif ch in ["2", "3", "5"]:
        acc = input("Account number: ")

        if acc not in accounts:
            print("Account not found")
            continue

        if ch == "2":
            accounts[acc].deposit(float(input("Amount: ")))

        elif ch == "3":
            accounts[acc].withdraw(float(input("Amount: ")))

        accounts[acc].display()

    elif ch == "4":
        a = input("Sender account: ")
        b = input("Receiver account: ")

        if a in accounts and b in accounts:
            amount = float(input("Amount: "))
            accounts[a].transfer(accounts[b], amount)
        else:
            print("Account not found")

    elif ch == "6":
        rate = float(input("New interest rate: "))
        BankAccount.update_rate(rate)

    elif ch == "7":
        break

    else:
        print("Invalid choice")