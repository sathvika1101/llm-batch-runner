import csv, os, time
from dotenv import load_dotenv
import anthropic

load_dotenv()
client = anthropic.Anthropic()
MODEL = os.environ["MODEL"]

SYSTEM_PROMPT = "You write short, accurate deal descriptions for a deals website."

COLUMNS = ["id", "product", "output", "word_count",
           "input_tokens", "output_tokens", "latency_ms", "error"]


def build_prompt(row):
    return f"""Write a deal description in 40 words or fewer for this product.
State the new price and the discount percentage. Only use the facts given.

Product: {row['product']}
Old price: {row['old_price']}
New price: {row['new_price']}
Discount: {row['discount_pct']}%"""


def generate(row):
    start = time.time()
    response = client.messages.create(
        model=MODEL,
        max_tokens=150,
        thinking={"type": "disabled"},
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": build_prompt(row)}],
    )
    latency_ms = round((time.time() - start) * 1000)
    text = "".join(b.text for b in response.content if b.type == "text").strip()
    return {
        "output": text,
        "word_count": len(text.split()),
        "input_tokens": response.usage.input_tokens,
        "output_tokens": response.usage.output_tokens,
        "latency_ms": latency_ms,
    }


def main():
    results = []
    with open("deals.csv", newline="") as f:
        for row in csv.DictReader(f):
            try:
                result = generate(row)
                results.append({"id": row["id"], "product": row["product"],
                                **result, "error": ""})
                print(f"Row {row['id']} done")
            except Exception as e:
                results.append({"id": row["id"], "product": row["product"],
                                "output": "", "word_count": 0,
                                "input_tokens": 0, "output_tokens": 0,
                                "latency_ms": 0, "error": str(e)})
                print(f"Row {row['id']} FAILED: {e}")

    with open("outputs.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(results)

    print(f"Finished: {len(results)} rows written to outputs.csv")


if __name__ == "__main__":
    main()
    