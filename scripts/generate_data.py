import json
import random
from pathlib import Path
from datetime import datetime, timedelta

import pandas as pd

BASE = Path(__file__).resolve().parent.parent
RAW = BASE / "data" / "raw"
RAW.mkdir(parents=True, exist_ok=True)

random.seed(42)
start = datetime(2023, 1, 1)

products = [
    {
        "product_id": f"SAMS-{i:08d}",
        "name": f"Samsung Product {i}",
        "category": random.choice(["Mobile", "TV", "Home", "Accessories", "Wearables"]),
        "price": round(random.uniform(29.99, 1999.99), 2),
    }
    for i in range(1, 51)
]
pd.DataFrame(products).to_csv(RAW / "products.csv", index=False)

orders = []
for i in range(1, 3001):
    dt = start + timedelta(days=random.randint(0, 365))
    prod = random.choice(products)
    qty = random.randint(1, 5)
    orders.append(
        {
            "order_id": f"ORD-{i:06d}",
            "product_id": prod["product_id"],
            "amount": round(prod["price"] * qty, 2),
            "quantity": qty,
            "date": dt.strftime("%Y-%m-%d"),
            "year": dt.year,
            "quarter": (dt.month - 1) // 3 + 1,
            "month": dt.strftime("%B"),
        }
    )
pd.DataFrame(orders).to_csv(RAW / "orders.csv", index=False)

events = []
for i in range(500):
    dt = start + timedelta(days=random.randint(0, 365), minutes=random.randint(0, 1440))
    events.append(
        {
            "event_id": f"EVT-{i:06d}",
            "product_id": random.choice(products)["product_id"],
            "event_type": random.choice(["view", "add_to_cart", "purchase"]),
            "timestamp": dt.isoformat(),
        }
    )
with open(RAW / "events.jsonl", "w") as f:
    for e in events:
        f.write(json.dumps(e) + "\n")

print(f"Generated: {RAW / 'products.csv'}, {RAW / 'orders.csv'}, {RAW / 'events.jsonl'}")
