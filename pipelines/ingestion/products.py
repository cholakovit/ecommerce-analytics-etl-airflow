import pandas as pd

from config.settings import DATA_STAGED, PRODUCTS_CSV

def run() -> str:
    DATA_STAGED.mkdir(parents=True, exist_ok=True) # create the directory if it doesn't exist
    df = pd.read_csv(PRODUCTS_CSV) # read the products CSV file

    df = df.dropna(subset=["product_id", "price"]) # drop rows with missing product_id or price
    df["price"] = pd.to_numeric(df["price"], errors="coerce") # convert the price column to a numeric type
    df = df[df["price"] > 0] # drop rows with price <= 0
    df = df.drop_duplicates(subset=["product_id"]) # drop duplicate product_id

    out = DATA_STAGED / "products.parquet" # create the output file path
    df.to_parquet(out, index=False) # write the DataFrame to the output file
    return str(out) # return the output file path as a string