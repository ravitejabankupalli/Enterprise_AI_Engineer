import json
from dataclasses import asdict
from pathlib import Path
import account

def save_accounts(accounts: list[account.accounts], path: str) -> None:
    data = [asdict(acc) for acc in accounts]          # Accounts → dicts
    Path(path).write_text(json.dumps(data, indent=2))  # dicts → JSON text → file

def load_accounts(path: str) -> list[account.accounts]:
    p = Path(path)
    if not p.exists():
        return []                                      # no file yet = no accounts
    data = json.loads(p.read_text())                   # file → JSON text → dicts
    return [account.accounts(**d) for d in data]                # dicts → Accounts