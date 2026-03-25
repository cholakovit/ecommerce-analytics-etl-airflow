import pandas as pd
from config.settings import DATA_STAGED

def run() -> str:
    orders = pd.read_parquet(DATA_STAGED / "orders.parquet") # read the orders parquet file
    products = pd.read_parquet(DATA_STAGED / "products.parquet") # read the products parquet file

    orders = orders.drop_duplicates() # drop duplicate orders
    products = products.drop_duplicates(subset=["product_id"]) # drop duplicate product_id

    orders.to_parquet(DATA_STAGED / "orders_clean.parquet", index=False) # write the cleaned orders to a parquet file
    products.to_parquet(DATA_STAGED / "products_clean.parquet", index=False) # write the cleaned products to a parquet file
    return str(DATA_STAGED)