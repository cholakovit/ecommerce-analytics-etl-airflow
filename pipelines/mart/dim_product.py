import pandas as pd
from config.settings import DATA_MART, DATA_STAGED

def run() -> str:
    DATA_MART.mkdir(parents=True, exist_ok=True) # create the directory if it doesn't exist
    # read the products parquet file
    products = pd.read_parquet(DATA_STAGED / "products_clean.parquet")

    # select the columns we need for the dimension table
    dim = products[["product_id", "name", "category", "price"]].drop_duplicates(subset=["product_id"])

    out = DATA_MART / "dim_product.parquet" # create the output file path
    dim.to_parquet(out, index=False) # write the dimension table to a parquet file
    return str(out) # return the output file path as a string