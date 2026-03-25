import pandas as pd

from config.settings import DATA_MART, DATA_STAGED

def run() -> str:
    DATA_MART.mkdir(parents=True, exist_ok=True)
    df = pd.read_parquet(DATA_STAGED / "joined.parquet")
    cols = [c for c in ["order_id", "product_id", "amount", "quantity", "date", "category", "name", "price"] if c in df.columns]
    fact = df[cols].copy()
    if "date" in fact.columns:
        fact["date"] = pd.to_datetime(fact["date"]).dt.date
    out = DATA_MART / "fact_sales.parquet"
    fact.to_parquet(out, index=False)
    return str(out)