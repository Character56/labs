class BankAccount:
    def __init__(self, account_holder, balance=0):
        self.account_holder = account_holder
        if balance < 0:
            raise ValueError("Начальный баланс не может быть отрицательным.")
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Сумма должна быть положительной!")
            return
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            print("Сумма должна быть положительной!")
        elif amount > self.balance:
            print("Недостаточно средств!")
        else:
            self.balance -= amount

    def get_balance(self):
        return self.balance


if __name__ == "__main__":
    account = BankAccount("Ivanov", 100)
    account.deposit(50)
    account.withdraw(200)
    account.withdraw(30)
    print(account.get_balance())
