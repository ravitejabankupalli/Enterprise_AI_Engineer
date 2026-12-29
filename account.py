from dataclasses import dataclass

@dataclass
class Account:
	owner: str
	balance:float=0.0

	def deposit(self, amount:float) -> None:
		if amount<=0:
			print("Deposit amount must be positive")
			return
		self.balance+=amount


	def withdraw(self, amount:float) -> bool:
		if amount<=0:
			print("Withdraw amount must be positive")
			return False
		if self.balance<amount:
			print("insufficient Funds")
			return False
		else:
			self.balance-=amount
			print("Withdraw successful of amount {}, The current balance is {}".format(amount,self.balance))
			return True


if __name__ == "__main__":
    acc = Account("ravi", 5000)
    print(acc)
    acc.deposit(2500)
    acc.withdraw(2000)
