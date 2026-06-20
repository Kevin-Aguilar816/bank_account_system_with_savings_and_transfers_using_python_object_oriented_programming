import unittest
from bank_system import Bank, User, BankAccount, SavingsAccount


class TestBankSystem(unittest.TestCase):

    def test_bank_account(self):
        account = BankAccount()
        self.assertEqual(account.balance, 0)
        account.deposit(100)
        self.assertEqual(account.balance, 100)
        account.withdraw(50)
        self.assertEqual(account.balance, 50)

    def test_savings_account(self):
        account = SavingsAccount(balance=1000, interest_rate=0.05)
        account.apply_interest()
        self.assertEqual(account.balance, 1050)

    def test_user(self):
        user = User(1, "Alice")
        self.assertEqual(user.name, "Alice")
        account = BankAccount()
        user.add_account(account)
        self.assertEqual(len(user.get_accounts()), 1)
        user.remove_account(account.account_number)
        self.assertEqual(len(user.get_accounts()), 0)

    def test_bank(self):
        bank = Bank()
        user1 = User(1, "Alice")
        user2 = User(2, "Bob")
        bank.add_user(user1)
        bank.add_user(user2)
        self.assertEqual(len(bank.users), 2)

        account1 = BankAccount()
        account2 = SavingsAccount(interest_rate=0.05)
        user1.add_account(account1)
        user2.add_account(account2)
        bank.transfer(account1, account2, 200)
        self.assertEqual(account1.balance, 0)
        self.assertEqual(account2.balance, 200)


if __name__ == '__main__':
    unittest.main()
