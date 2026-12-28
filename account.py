# ## This programm is there to practice accounts class with methods like deposit, withdraw, and check balance.
# class Account():
#     def __init__(self, accountHolderName, accountBalance):
#         self.accountHolderName=accountHolderName
#         self.accountBalance=accountBalance

#     def deposit(self, amount):

#         if amount==0 or amount<=0:
            
#             print("Enter Valid Number")

#         else:

#             self.accountBalance+=float(amount)
#             print("Deposited: {}, you current account balance is {}".format(amount, self.accountBalance))


#     def withdraw(self, amount):

#         if float(amount)>self.accountBalance:

#             print("Insufficient Balance")

#         elif amount<=0:

#             print("please enter valid numbers only")

#         else:

#             self.accountBalance=self.accountBalance-amount

#             print("With draw successful")
#             print("Dear {}, you current balance ater withdrawing {} is {}".format(self.accountHolderName, amount, self.accountBalance))


#     def checkBalance(self):

#         print("Dear {} your current account balance is {}".format(self.accountHolderName, self.accountBalance))


# class savingsAccount(Account):
#     INTREST_RATE=0.04

#     def withdraw(self,amount):
#         if self.accountBalance-amount<1000:
#             print("Minimum balance ₹1,000 required")
#             return
#         super().withdraw(amount)

#     def add_interest(self):
#         interest=self.accountBalance*self.INTREST_RATE
#         self.accountBalance+=interest
#         print("Interest added: ₹{}. New balance: ₹{}".format(interest,self.accountBalance))





# s = savingsAccount("Ravi", 50000)
# s.checkBalance()
# s.deposit(20000)
# s.withdraw(69500)
# s.withdraw(69000)
# s.add_interest()


from dataclasses import dataclass

@dataclass
class accounts:
	owner: str
	balance:float=0.0

	def deposit(self, amount:float) -> None:
		if amount<=0:
			print("Deposit amount must be positive")
			return
		self.balance+=amount


	def withdraw(self, amount:float) -> bool:
		if self.balance<amount:
			print("insufficient Funds")
			return False
		else:
			self.balance-=amount
			print("Withdraw successful of amount {}, The current balance is {}".format(amount,self.balance))
			return True


acc=accounts('ravi',5000)
print(acc)
acc.deposit(2500)
print(acc)
acc.withdraw(2000)
