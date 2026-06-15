#Exercise 4: Account Class
#1. Create an Account class with account_number and balance.
#2. Create two account objects with different balances.
#3. Display messages when the accounts are created and destroyed.

class Account:
    def __init__(self, account_number, balance):
        self.account_number = account_number
        self.balance = balance
        print(f"Account {self.account_number} {self.balance}  created.")
        
    def __del__(self):
        print(f"Account {self.account_number} {self.balance}  deleted.")

account1 = Account(123456789012 , 500)
account2 = Account(987654321098 , 1000)