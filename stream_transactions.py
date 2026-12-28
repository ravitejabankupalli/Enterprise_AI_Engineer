import csv

import logging

logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)

def read_transactions(path):
    with open(path) as f:
        reader = csv.DictReader(f)
        for row in reader:
            row["amount"]=float(row["amount"])
            yield row

def large_debits(transactions, limit):
    for t in transactions:
        if t["amount"] < 0 and abs(t["amount"]) > limit:
            yield t
path = "transactions.csv"
try:
    logging.info("Started processing")
    for t in large_debits(read_transactions(path), 10000):
        logging.warning(f"Large debit: {t["description"]} of amount {t["amount"]}")
except FileNotFoundError as e:
    logging.error(f"File not found: {e}")
