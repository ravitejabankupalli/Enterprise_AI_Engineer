import account
from storage import save_accounts, load_accounts

accs = [account.Account("ravi", 5000), account.Account("vaishu", 8000)]
accs[0].deposit(2500)
save_accounts(accs, "accounts.json")

loaded = load_accounts("accounts.json")
print(loaded)   # [Account(owner='ravi', balance=7500), Account(owner='vaishu', balance=8000)]