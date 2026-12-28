import csv

def read_transactions(path):
    with open(path) as f:
        reader = csv.DictReader(f)
        for row in reader:
            # TODO: convert row["amount"] to a float
            row["amount"]=float(row["amount"])
            # TODO: yield the row
            yield row

def large_debits(transactions, limit):
    for t in transactions:
        # TODO: yield t only if the amount is a debit bigger than the limit
        #       (debits are negative, so think about how to compare)
        if t["amount"] < 0 and abs(t["amount"]) > limit:
            yield t

for t in large_debits(read_transactions("transactions.csv"), 10000):
    print(t["date"], t["description"], t["amount"])