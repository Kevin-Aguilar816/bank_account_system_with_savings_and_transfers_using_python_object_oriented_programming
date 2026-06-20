class User:
    def __init__(self, user_id, name):
        self.user_id = user_id
        self.name = name
        self.accounts = []

    def add_account(self, account):
        self.accounts.append(account)
        print(f"Account {account.account_number} added to user {self.name}")

    def remove_account(self, account_number):
        self.accounts = [
            acc for acc in self.accounts if acc.account_number != account_number]
        print(f"Account {account_number} removed from user {self.name}")

    def get_accounts(self):
        return self.accounts
