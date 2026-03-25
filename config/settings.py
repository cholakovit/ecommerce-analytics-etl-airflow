from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
DATA_RAW = BASE / "data" / "raw"
DATA_STAGED = BASE / "data" / "staged"
DATA_MART = BASE / "data" / "mart"

PRODUCTS_CSV = DATA_RAW / "products.csv"
ORDERS_CSV = DATA_RAW / "orders.csv"
EVENTS_JSONL = DATA_RAW / "events.jsonl"