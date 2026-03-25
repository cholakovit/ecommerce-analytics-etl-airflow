import pandas as pd
from config.settings import DATA_STAGED

def run() -> str:
    orders = pd.read_parquet(DATA_STAGED / "orders_clean.parquet") # read the cleaned orders parquet file
    products = pd.read_parquet(DATA_STAGED / "products_clean.parquet") # read the cleaned products parquet file

    joined = orders.merge(products, on="product_id", how="left") # join the orders and products on product_id

    out = DATA_STAGED / "joined.parquet" # create the output file path
    joined.to_parquet(out, index=False) # write the joined DataFrame to the output file
    return str(out) # return the output file path as a string