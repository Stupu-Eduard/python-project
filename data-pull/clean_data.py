import pandas as pd

def clean_data(df: pd.DataFrame):

    # Clean data so it won't affect backtests
    df = df.sort_values("open_time")
    prev_len = len(df) 
    df = df.drop_duplicates(subset=["open_time"], keep="first")
    cur_len = len(df)
    print(f"Found: {prev_len - cur_len} duplicates and deleted them!")
    df = df.reset_index(drop=True)

    expected_hours = pd.date_range(
        start=df["open_time"].min(),
        end=df["open_time"].max(),
        freq="1h"
    )

    missing_hours = expected_hours.difference(df["open_time"])

    print(f"There are missing: {len(missing_hours)} hours")
    print(f"The exact hours that are missed are: ")
    print(missing_hours)

    return df, missing_hours

if __name__ == "__main__":
    raw_df = pd.read_parquet("btcusdt_1h_2023_2025.parquet")
    clean_df, missing = clean_data(raw_df)
    clean_df.to_parquet("btcusdt_1h_2023_2025_clean.parquet", index=False)