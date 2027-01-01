import csv
import sys


def read_orders(path):
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        required = {"order_id", "kind", "amount"}
        missing = required - set(reader.fieldnames or [])
        if missing:
            raise SystemExit(f"{path}: missing columns {sorted(missing)}")
        return list(reader)


def split_refunds(rows):
    sales, refunds = [], []
    for row in rows:
        (refunds if row["kind"].strip().lower() == "refund" else sales).append(row)
    return sales, refunds


def net_by_order(sales, refunds):
    totals = {}
    for row in sales:
        totals[row["order_id"]] = totals.get(row["order_id"], 0.0) + float(row["amount"])
    unmatched = []
    for row in refunds:
        if row["order_id"] not in totals:
            unmatched.append(row["order_id"])
            continue
        totals[row["order_id"]] -= float(row["amount"])
    return totals, unmatched


if __name__ == "__main__":
    rows = read_orders(sys.argv[1])
    sales, refunds = split_refunds(rows)
    totals, unmatched = net_by_order(sales, refunds)
    print(f"orders: {len(totals)}  refund rows: {len(refunds)}  refunds with no sale: {len(unmatched)}")
