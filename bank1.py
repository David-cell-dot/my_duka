from datetime import datetime
today=datetime.today()
print(today)



class BankAccount:
    def __init__(self,account_no,balance,owner_name,date_opened):
        self.account_no=account_no
        self.balance=balance
        self.owner_name=owner_name
        self.date_opened=date_opened


def deposit(self,amount):
    self.balance+=amount
    print(f"Amount deposited is{amount}")