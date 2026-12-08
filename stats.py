import csv

with open("outputs.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

failed = [r for r in rows if r["error"] != ""]
total_in = sum(int(r["input_tokens"]) for r in rows)
total_out = sum(int(r["output_tokens"]) for r in rows)
avg_latency = round(sum(int(r["latency_ms"]) for r in rows) / len(rows))
over_40 = [r["id"] for r in rows if int(r["word_count"]) > 40]

print("Rows:", len(rows))
print("Failed rows:", len(failed))
print("Total input tokens:", total_in)
print("Total output tokens:", total_out)
print("Average latency (ms):", avg_latency)
print("Outputs over 40 words:", len(over_40), over_40)

# Fill these from Anthropic's pricing page (dollars per 1 million tokens)
INPUT_PRICE = 0.10
OUTPUT_PRICE = 0.50
cost = total_in / 1_000_000 * INPUT_PRICE + total_out / 1_000_000 * OUTPUT_PRICE
print("Estimated cost ($):", round(cost, 4))