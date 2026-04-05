class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        self.balance -= amount


# user enters starting balance
start_balance = int(input("Enter starting balance: "))

# create object
obj = BankAccount(start_balance)

# deposit
amount = int(input("Enter amount to deposit: "))
obj.deposit(amount)

# withdraw
amount = int(input("Enter amount to withdraw: "))
obj.withdraw(amount)

# final balance
print("Final balance:", obj.balance)


