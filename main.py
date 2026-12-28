import account
from storage import save_accounts, load_accounts

accs = [account.accounts("ravi", 5000), account.accounts("vaishu", 8000)]
accs[0].deposit(2500)
save_accounts(accs, "accounts.json")

loaded = load_accounts("accounts.json")
print(loaded)   # [Account(owner='ravi', balance=7500), Account(owner='vaishu', balance=8000)]