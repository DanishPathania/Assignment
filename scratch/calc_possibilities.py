import pandas as pd
import numpy as np

# Load data
df = pd.read_csv("data.csv")

# Ensure numeric close
df['close'] = pd.to_numeric(df['close'], errors='coerce')
df = df.dropna(subset=['close'])

# Window size
window = 5

# Compute standard rolling mean
df['rm'] = df['close'].rolling(window=window).mean()

# Different signal definitions
# 1. close > rolling_mean
df['sig_greater'] = (df['close'] > df['rm']).astype(float)
# 2. close >= rolling_mean
df['sig_greater_equal'] = (df['close'] >= df['rm']).astype(float)
# 3. close > rolling_mean, with NaN preserved
df['sig_nan'] = np.where(df['rm'].isna(), np.nan, (df['close'] > df['rm']).astype(float))
# 4. close > rolling_mean.shift(1)
df['rm_shifted'] = df['rm'].shift(1)
df['sig_shifted'] = (df['close'] > df['rm_shifted']).astype(float)
# 5. close > rolling_mean.shift(1), with NaN preserved
df['sig_shifted_nan'] = np.where(df['rm_shifted'].isna(), np.nan, (df['close'] > df['rm_shifted']).astype(float))

results = []

def add_result(desc, series, slice_start):
    s = series.iloc[slice_start:]
    mean_val = s.mean() # ignores NaN
    results.append(f"{desc} (iloc[{slice_start}:]): {mean_val:.6f} (rounds to {mean_val:.4f})")

# Check combinations
for desc, series in [
    ("close > rm (as 0/1)", df['sig_greater']),
    ("close >= rm (as 0/1)", df['sig_greater_equal']),
    ("close > rm (NaN preserved)", df['sig_nan']),
    ("close > rm.shift(1) (as 0/1)", df['sig_shifted']),
    ("close > rm.shift(1) (NaN preserved)", df['sig_shifted_nan']),
]:
    for start in [0, window-1, window]:
        add_result(desc, series, start)

# Write results
with open("scratch/results.txt", "w") as f:
    for r in results:
        f.write(r + "\n")

print("Done calculating.")
