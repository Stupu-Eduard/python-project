import io
import requests
import pandas as pd

def fetch_month(year : int, month : int):
    url = f"https://data.binance.vision/data/spot/monthly/klines/BTCUSDT/1h/BTCUSDT-1h-{year}-{month:02d}.zip"
    
    # We keep the .zip file in ram to not waste ressources
    r = requests.get(url)

    if r.status_code != 200:
       print("Invalid year or month")
       return None

    print(f"Downloading Year = {year}, Month = {month}")
    file_in_ram = io.BytesIO(r.content)
    df = pd.read_csv(file_in_ram, compression="zip", header=None)

    # Binance data has 12 columns. We keep the first 6 "OHLCV"
    df = df.iloc[:, :6]
    df.columns = ["open_time", "open", "high", "low", "close", "volume"]

    # Data since January 1st 2025 went from miliseconds (13 chars)  to  microseconds (16 chars) 
    df.loc[df["open_time"] > 10**14, "open_time"] //= 1000
    df["open_time"] = pd.to_datetime(df["open_time"], unit="ms", utc=True)

    return df

start_year = 2023
end_year = 2025

all_months = []
for current_year in range(start_year, end_year + 1):

    for current_month in range(1,13):
        # We concat each result into a final data frame to transform it to parquet 
        df = fetch_month(current_year,current_month)
        if df is not None:
            all_months.append(df)

final_df = pd.concat(all_months,ignore_index=True)
final_df.to_parquet(f"btcusdt_1h_{start_year}_{end_year}.parquet", index=False)
            

print(final_df.shape)
print(final_df.head())
