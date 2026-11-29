import argparse

parse=argparse.ArgumentParser(description="Mini Bank")
args=parse.add_argument("owner")
args=parse.add_argument("amount", type=float, default=0.0)
args=parse.parse_args()
print(f"Owner: {args.owner}, Amount: {args.amount}")

