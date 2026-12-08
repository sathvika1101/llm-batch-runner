import csv

rows = []

with open("deals.csv", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        rows.append(row)

for row in rows:
    if row["old_price"] == "" or row["discount_pct"] == "":
        print(f"Row {row['id']}: missing data, skipped")
        continue

    old = float(row["old_price"])
    new = float(row["new_price"])
    claimed = float(row["discount_pct"])

    real = (old - new) / old * 100

    if abs(real - claimed) > 1:
        print(f"Row {row['id']}: MISMATCH - claimed {claimed}%, real {real:.1f}%")

def get_price(row):
    return float(row["new_price"])
cheapest = sorted(rows, key=get_price)
priciest = sorted(rows, key=get_price, reverse=True)

print("\n3 cheapest deals:")
for row in cheapest[:3]:
    print(f"{row['product']} - ${row['new_price']}")

print("\n3 most expensive deals:")
for row in priciest[:3]:
    print(f"{row['product']} - ${row['new_price']}")