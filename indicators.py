import numpy as np 
import pandas as pd 

def sma(close: pd.Series, period: int) -> pd.Series:
    # SMA is simple a mean average
    return close.rolling(window=period).mean()

def ema(close: pd.Series, period: int) -> pd.Series:
    alpha = 2 / (period + 1)

    # Going through a for in pandas is much slower than using numpy 
    v = close.to_numpy(dtype=float)
    rez = np.empty_like(v) 
    rez[0] = v[0]

    # EMA is giving the current price a higher importance than the previous prices
    for i in range(1, len(v)):
        rez[i] = alpha * v[i] + (1 - alpha) * rez[i - 1]

    # From 0:period-2 we can't calculate the EMA so is NaN
    rez[:period - 1] = np.nan
    
    return pd.Series(rez, index=close.index)


if __name__ == "__main__":
    path_to_df = "data-pull/btcusdt_1h_2023_2025_clean.parquet"
    df = pd.read_parquet(path_to_df)

    sma_20 = sma(df["close"], 20)
    print("SMA:")
    print(sma_20.head(25))

    ema_20 = ema(df["close"], 20)
    print("EMA:")
    print(ema_20.head(25))
    