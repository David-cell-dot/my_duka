





class Bank_Account:
    def __init__(self,account_number,owner_name,balance,date_opened):
     self.account_number=account_number
     self.owner_name=owner_name
     self.balance=balance
     self.date_opened=date_opened


    def deposit(self,amount):
       print(f"{self.Account_number} deposit {amount}")

    def withdraw(self,amount):
       print(f"{self.Account_number} withdraw {amount}")

    def check_balance(self,balance):
       print(f"{self.Account_number} check_balance {balance}")

    def  get_display_info(self):
       print("display_info")
       print(f"Account_number{self.Account_number}-Owner_name{self.owner_name}-Balance{self.balance}-Date_opened{self.Date_opened}")
    def close_account(self):
        print(f"{self.account_number} close_account")




#object1
Bankaccount1=Bankaccount("119933","mike","1000000","6-06-2026")
print(type(Bankaccount1))
print(Bankaccount1.Account_number)
print(Bankaccount1.owner_name)
print(Bankaccount1.balance)
print(Bankaccount1.Date_opened)
print(Bankaccount1.deposit("500000"))
print(Bankaccount1.withdraw("200000"))
print(Bankaccount1.check_balance("balance"))
print(Bankaccount1.get_display_info)
print(Bankaccount1.close_account)




class bank_account:
   def __init__(self,Account_number,Owner_name,Date_opened):
      self.account_number=Account_number
      self.Owner_name=Owner_name
      self.Date_opened=Date_opened

   def withdraw(self,amount):
      print(f"{self.account_number} withdraw  {amount} ksh.")

   def Deposit(self,amount):
      print(f"{self.account_number} Deposit {amount} ksh") 
   def check_balance(self):
      print(f"{self.account_number} check_balance ")
   def display_info(self):
      print("display_info")
      print(f"self.account_number=Account_number",
       "self.Owner_name=Owner_name",
      "self.Date_opened=Date_opened")


   def close_account(self):
      print(f"{self.account_number} close_account")


#object2
bank_account2=bank_account("12345","David","5-6-2026")
print(type(bank_account2))
print(bank_account2.withdraw("20000"))
print(bank_account2.Deposit("120000"))
print(bank_account2.check_balance())
print(bank_account2.display_info)
print(bank_account2.close_account)


#object3
bank_account3=bank_account("56789","Joseph","23-6-2020")
print(type(bank_account3))
print(bank_account3.withdraw("60000"))
print(bank_account3.Deposit("10000"))
print(bank_account3.check_balance())
print(bank_account3.display_info)
print(bank_account3.close_account)