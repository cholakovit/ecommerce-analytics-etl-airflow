import pandas as pd
from config.settings import DATA_STAGED, ORDERS_CSV

def run() -> str:
    DATA_STAGED.mkdir(parents=True, exist_ok=True) # create the directory if it doesn't exist
    df = pd.read_csv(ORDERS_CSV) # read the orders CSV file

    df = df.dropna(subset=["order_id", "amount", "quantity", "date"]) # drop rows with missing order_id, amount, quantity, or date
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce") # convert the amount column to a numeric type
    df = df[df["amount"] > 0] # drop rows with amount <= 0
    df["date"] = pd.to_datetime(df["date"], errors="coerce") # convert the date column to a datetime type
    df = df.dropna(subset=["date"]) # drop rows with missing date

    out = DATA_STAGED / "orders.parquet" # create the output file path
    df.to_parquet(out, index=False) # write the DataFrame to the output file
    return str(out) # return the output file path as a string