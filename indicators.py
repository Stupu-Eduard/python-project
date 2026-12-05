import numpy as np 
import pandas as pd 

def sma(close: pd.Series, period: int) -> pd.Series:
    # SMA is simple a mean average
    return close.rolling(window=period).mean()

def ema(close: pd.Series, period: int) -> pd.Series:
    alpha = 2 / (period + 1)

    # Going through a for in pandas is much slower than using numpy 
    v = close.to_numpy(dtype=float)
    rez = np.full_like(v, np.nan) 
    
    # If input data has nan, we need to skip it because it will make all data nan
    start = 0
    while start < len(v) and np.isnan(v[start]):
        start += 1

    if start == len(v):
        return pd.Series(rez, index=close.index)

    rez[start] = v[start]
    # EMA is giving the current price a higher importance than the previous prices
    for i in range(start + 1, len(v)):
        rez[i] = alpha * v[i] + (1 - alpha) * rez[i - 1]
    
    # We need period - 1 values to be able to calculate the start of ema
    rez[start:start + period - 1] = np.nan

    return pd.Series(rez, index=close.index)

def macd(close: pd.Series, fast_period=12, slow_period=26, signal_period=9):
    macd_line = ema(close, fast_period) - ema(close, slow_period)
    signal_line = ema(macd_line,signal_period)

    # For the price to be bullish, 
    # the macd_line indicating present must be above the average (signal_line)
    histogram = macd_line - signal_line

    return macd_line, signal_line, histogram

def rsi(close: pd.Series, period=14):
    diff = close.diff(1)
    gains = diff.where(diff>0, 0.0)
    losses = -diff.where(diff<0, 0.0)

    alpha_val = 1/period
    
    gains_avg = gains.ewm(alpha=alpha_val, min_periods=period, adjust=False).mean()
    losses_avg = losses.ewm(alpha=alpha_val, min_periods=period, adjust=False).mean()
    rs = gains_avg / losses_avg

    # The percentage of gains against losses
    return 100 - 100/(1 + rs)

if __name__ == "__main__":
    path_to_df = "data-pull/btcusdt_1h_2023_2025_clean.parquet"
    df = pd.read_parquet(path_to_df)

    sma_20 = sma(df["close"], 20)
    print("SMA:")
    print(sma_20.head(25))

    ema_20 = ema(df["close"], 20)
    print("EMA:")
    print(ema_20.head(25))
    
    # We check our indicators against reference indicators

    from ta.trend import sma_indicator, ema_indicator, MACD
    from ta.momentum import rsi as ta_rsi

    # Example parameters
    par_sma, par_ema, par_rsi = 30, 25, 20

    ref_sma = sma_indicator(df["close"], window=par_sma)
    ref_ema = ema_indicator(df["close"], window=par_ema)
    ref_rsi = ta_rsi(df["close"], window=par_rsi)

    par_fast, par_slow, par_sign = 15, 30, 12
    obj = MACD(df["close"], window_fast=par_fast, window_slow=par_slow, window_sign=par_sign)
    ref_line = obj.macd()
    ref_sig = obj.macd_signal()
    ref_hist = obj.macd_diff()
    
    print("We check if our indicators functions return the same values as the reference.")
    
    our_sma = sma(df["close"],par_sma)
    sma_bool = np.allclose(our_sma, ref_sma, equal_nan=True)
    print(f"SMA: {sma_bool}")


    our_ema = ema(df["close"],par_ema)
    ema_bool = np.allclose(our_ema, ref_ema, equal_nan=True)
    print(f"EMA: {ema_bool}")


    our_rsi = rsi(df["close"],par_rsi)
    rsi_bool = np.allclose(our_rsi, ref_rsi, equal_nan=True)
    print(f"RSI: {rsi_bool}")


    our_macd = macd(df["close"],par_fast,par_slow,par_sign)
    macd_bool = np.allclose(our_macd, (ref_line,ref_sig,ref_hist), equal_nan=True)
    print(f"MACD: {macd_bool}")