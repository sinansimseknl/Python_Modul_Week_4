class Account:
    def __init__(self, owner: str, balance: float = 0.0) -> None:
        self.owner = owner
        self.balance = balance

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.balance += amount
        print(f"Deposited {amount:.2f}. New balance: {self.balance:.2f}")

    def money_check(self, amount: float) -> bool:
        return self.balance >= amount

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return
        if not self.money_check(amount):
            print(f"Insufficient funds. Available balance: {self.balance:.2f}")
            return
        self.balance -= amount
        print(f"Withdrew {amount:.2f}. New balance: {self.balance:.2f}")

    def display_balance(self) -> None:
        print(f"Account ({self.owner}) balance: {self.balance:.2f}")


class Customer:
    def __init__(self, name: str, balance: float = 0.0) -> None:
        self.name = name
        self.account = Account(name, balance)

    def show_balance(self) -> None:
        self.account.display_balance()


if __name__ == "__main__":
    customer = Customer("Sinan", 100.0)
    customer.show_balance()
    customer.account.deposit(50.0)
    customer.account.withdraw(200.0)
    customer.account.withdraw(75.0)
    customer.show_balance()