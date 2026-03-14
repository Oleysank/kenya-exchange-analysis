import pandas as pd
import numpy as np

np.random.seed(42)
# Generate daily dates for 5 years
dates = pd.date_range(start="2021-01-01", periods=1825, freq='D')

# Simulate a KES rate starting at 110
# We use np.cumsum so today's price is yesterday's price + a small random change
rates = 110 + np.cumsum(np.random.normal(0.02, 0.4, len(dates))) 

df = pd.DataFrame({'Date': dates, 'Exchange_Rate': rates})

# Adding missing values (simulating holidays or system downtime)
df.loc[df.sample(frac=0.05).index, 'Exchange_Rate'] = np.nan

df.to_csv("usd_kes_raw.csv", index=False)
print("Success: usd_kes_raw.csv created with temporal gaps.")

#  CALCULATE VOLATILITY (30-Day Rolling Std Dev)
df['Volatility'] = df['Rate_Cleaned'].rolling(window=30).std()

# CREATE A TWO-PANEL PLOT
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 10), sharex=True)

# Top Panel: Price Trend
ax1.plot(df.index, df['Rate_Cleaned'], color='gray', alpha=0.3)
ax1.plot(df.index, df['30D_MA'], color='red', label='30D Trend')
ax1.set_title('USD/KES Price Momentum', fontsize=12)
ax1.legend()