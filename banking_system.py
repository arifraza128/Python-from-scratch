

from abc import ABC, abstractmethod
from datetime import datetime


class BankAccount(ABC):

    def __init__(self, name, account_number, balance=0):
        self.name = name
        self.account_number = account_number
        self.__balance = balance
        self.transactions = []

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            print("Invalid deposit amount!")
            return

        self.__balance += amount
        self.add_transaction("Deposit", amount)
        print("Money deposited successfully!")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount!")
            return

        if amount > self.__balance:
            print("Insufficient balance!")
            return

        self.__balance -= amount
        self.add_transaction("Withdrawal", amount)
        print("Withdrawal successful!")

    def transfer(self, receiver, amount):
        if amount <= 0:
            print("Invalid transfer amount!")
            return

        if amount > self.__balance:
            print("Insufficient balance!")
            return

        self.__balance -= amount
        receiver._BankAccount__balance += amount

        self.add_transaction("Transfer Sent", amount)
        receiver.add_transaction("Transfer Received", amount)

        print("Transfer completed successfully!")

    def add_transaction(self, transaction_type, amount):
        self.transactions.append({
            "type": transaction_type,
            "amount": amount,
            "date": datetime.now().strftime("%d-%m-%Y %H:%M")
        })

    @abstractmethod
    def account_type(self):
        pass

    def show_details(self):
        print("\nAccount Details")
        print("----------------")
        print("Name:", self.name)
        print("Account:", self.account_number)
        print("Type:", self.account_type())
        print("Balance: ₹", self.balance)


class SavingsAccount(BankAccount):

    def account_type(self):
        return "Savings Account"

    def withdraw(self, amount):
        if amount > 25000:
            print("Daily withdrawal limit exceeded!")
        else:
            super().withdraw(amount)


class CurrentAccount(BankAccount):

    def account_type(self):
        return "Current Account"


class Bank:

    def __init__(self):
        self.accounts = {}

    def create_account(self, name, account_number, account_type):
        if account_number in self.accounts:
            print("Account already exists!")
            return

        if account_type == "1":
            account = SavingsAccount(name, account_number)
        elif account_type == "2":
            account = CurrentAccount(name, account_number)
        else:
            print("Invalid account type!")
            return

        self.accounts[account_number] = account
        print("Account created successfully!")

    def get_account(self, account_number):
        account = self.accounts.get(account_number)

        if not account:
            print("Account not found!")

        return account

    def show_transactions(self, account_number):
        account = self.get_account(account_number)

        if account:
            print("\nTransaction History")

            for transaction in account.transactions:
                print(
                    transaction["date"],
                    transaction["type"],
                    "₹", transaction["amount"]
                )


def main():

    bank = Bank()

    while True:

        print("\n===== SMART BANKING SYSTEM =====")
        print("1. Create Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Transfer Money")
        print("5. Check Account Details")
        print("6. Transaction History")
        print("7. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Enter customer name: ")
            number = input("Enter account number: ")

            print("1. Savings Account")
            print("2. Current Account")

            account_type = input("Choose account type: ")

            bank.create_account(name, number, account_type)

        elif choice == "2":
            number = input("Account number: ")
            account = bank.get_account(number)

            if account:
                amount = float(input("Deposit amount: "))
                account.deposit(amount)

        elif choice == "3":
            number = input("Account number: ")
            account = bank.get_account(number)

            if account:
                amount = float(input("Withdrawal amount: "))
                account.withdraw(amount)

        elif choice == "4":
            sender_number = input("Your account number: ")
            receiver_number = input("Receiver account number: ")

            sender = bank.get_account(sender_number)
            receiver = bank.get_account(receiver_number)

            if sender and receiver:
                amount = float(input("Transfer amount: "))
                sender.transfer(receiver, amount)

        elif choice == "5":
            number = input("Account number: ")
            account = bank.get_account(number)

            if account:
                account.show_details()

        elif choice == "6":
            number = input("Account number: ")
            bank.show_transactions(number)

        elif choice == "7":
            print("Thank you for using Smart Banking System!")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
