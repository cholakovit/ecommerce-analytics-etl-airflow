import pandas as pd

from config.settings import DATA_STAGED

def run() -> str:
    df = pd.read_parquet(DATA_STAGED / "joined.parquet") # read the joined parquet file

    # daily sales aggregation by date 
    daily_sales = df.groupby("date", as_index=False).agg(
        total_amount=("amount", "sum"),
        order_count=("order_id", "nunique"),
        quantity_count=("quantity", "sum"),
    )

    by_category = df.groupby("category", as_index=False).agg(
        total_amount=("amount", "sum"),
        order_count=("order_id", "nunique"),
    )

    out_daily = DATA_STAGED / "daily_sales.parquet" # create the output file path for daily sales
    out_category = DATA_STAGED / "sales_by_category.parquet" # create the output file path for sales by category
    daily_sales.to_parquet(out_daily, index=False)
    by_category.to_parquet(out_category, index=False) # write the sales by category DataFrame to the output file
    return str(DATA_STAGED)