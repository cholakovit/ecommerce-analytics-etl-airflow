import pandas as pd
from config.settings import DATA_STAGED, EVENTS_JSONL
VALID_EVENT_TYPES = {"view", "add_to_cart", "purchase"}

def run() -> str:
    DATA_STAGED.mkdir(parents=True, exist_ok=True) # create the directory if it doesn't exist
    df = pd.read_json(EVENTS_JSONL, lines=True) # read the events JSONL file

    df = df.dropna(subset=["event_id", "product_id", "event_type", "timestamp"]) # drop rows with missing event_id, product_id, event_type, or timestamp
    df = df[df["event_type"].isin(VALID_EVENT_TYPES)] # drop rows with invalid event_type
    df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce") # convert the timestamp column to a datetime type
    df = df.dropna(subset=["timestamp"]) # drop rows with missing timestamp

    out = DATA_STAGED / "events.parquet" # create the output file path
    df.to_parquet(out, index=False) # write the DataFrame to the output file
    return str(out) # return the output file path as a string