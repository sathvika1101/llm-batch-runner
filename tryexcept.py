import csv

rows = []

with open("deals.csv", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        rows.append(row)

for row in rows:
    try :
        old = float(row["old_price"])
        new = float(row["new_price"])
        real = (old - new) / old * 100
        print(f"Row {row['id']}: real discount {real:.1f}%")
    except Exception as e:
        print(f"Row {row['id']}: ERROR - {e}")