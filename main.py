from abc import ABC, abstractmethod


# Abstract Base Class
class Account(ABC):

    def __init__(self, name, account_number, balance=0):
        self.name = name
        self.account_number = account_number
        self.__balance = balance
        self.__transactions = []

    def deposit(self, amount):

        if amount <= 0:
            print("Invalid deposit amount")
            return

        self.__balance += amount
        self.__transactions.append(
            f"Deposited: Rs. {amount}"
        )

        print("Deposit successful!")

    def withdraw(self, amount):

        if amount <= 0:
            print("Invalid withdrawal amount")

        elif amount > self.__balance:
            print("Insufficient balance")

        else:
            self.__balance -= amount
            self.__transactions.append(
                f"Withdrawn: Rs. {amount}"
            )

            print("Withdrawal successful!")

    def get_balance(self):
        return self.__balance

    def show_transactions(self):

        print("\nTransaction History")

        if not self.__transactions:
            print("No transactions available")

        else:
            for transaction in self.__transactions:
                print(transaction)

    @abstractmethod
    def account_type(self):
        pass


# Inheritance
class SavingsAccount(Account):

    def account_type(self):
        return "Savings Account"


class CurrentAccount(Account):

    def account_type(self):
        return "Current Account"


# Bank Class
class Bank:

    def __init__(self):
        self.accounts = {}
        self.next_account_number = 1001

    def create_account(self, name, account_type):

        account_number = self.next_account_number

        if account_type == "1":
            account = SavingsAccount(
                name, account_number
            )

        elif account_type == "2":
            account = CurrentAccount(
                name, account_number
            )

        else:
            print("Invalid account type")
            return

        self.accounts[account_number] = account
        self.next_account_number += 1

        print("\nAccount created successfully!")
        print("Name:", name)
        print("Account Number:", account_number)
        print("Account Type:", account.account_type())

    def find_account(self, account_number):
        return self.accounts.get(account_number)


# Main Program
def main():

    bank = Bank()

    while True:

        print("\n===== PYTHON BANKING SYSTEM =====")
        print("1. Create Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Check Balance")
        print("5. Transaction History")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":

            name = input("Enter account holder name: ")

            print("\n1. Savings Account")
            print("2. Current Account")

            account_type = input("Choose account type: ")

            bank.create_account(name, account_type)

        elif choice in ["2", "3", "4", "5"]:

            try:
                account_number = int(
                    input("Enter account number: ")
                )

            except ValueError:
                print("Invalid account number")
                continue

            account = bank.find_account(account_number)

            if account is None:
                print("Account not found")
                continue

            if choice == "2":

                try:
                    amount = float(
                        input("Enter deposit amount: ")
                    )
                    account.deposit(amount)

                except ValueError:
                    print("Invalid amount")

            elif choice == "3":

                try:
                    amount = float(
                        input("Enter withdrawal amount: ")
                    )
                    account.withdraw(amount)

                except ValueError:
                    print("Invalid amount")

            elif choice == "4":

                print("Account Holder:", account.name)
                print("Account Type:", account.account_type())
                print("Available Balance:", account.get_balance())

            elif choice == "5":

                account.show_transactions()

        elif choice == "6":

            print("Thank you for using Python Banking System!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
