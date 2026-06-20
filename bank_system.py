from bank_system_functionalities import Bank
from user_account_functionalities import User
from bank_account_functionalities import BankAccount
from savings_account_functionalities import SavingsAccount

if __name__ == "__main__":
    # Create bank instance
    bank = Bank()

# Create users
user1 = User(1, "Alice")
user2 = User(2, "Bob")

# Add users to the bank
bank.add_user(user1)
bank.add_user(user2)

# Create accounts for users
account1 = BankAccount()
account2 = SavingsAccount(interest_rate=0.05)

# Add accounts to users
user1.add_account(account1)
user2.add_account(account2)

# Perform transactions
account1.deposit(1000)
account1.withdraw(500)
account2.deposit(2000)
account2.apply_interest()

# Transfer money
bank.transfer(account1, account2, 200)
