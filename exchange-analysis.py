import pandas as pd
import matplotlib.pyplot as plt

# 1. LOAD DATA & SET INDEX
# In time-series, the Date must be the index for pandas to understand time
df = pd.read_csv("usd_kes_raw.csv")
df['Date'] = pd.to_datetime(df['Date'])
df.set_index('Date', inplace=True)

# 2. TEMPORAL CLEANING (Forward Fill)
# Instead of Median, we carry the last known price forward
df['Rate_Cleaned'] = df['Exchange_Rate'].ffill()

# 3. CALCULATE MOVING AVERAGES (Smoothing the Noise)
# 7-day average (Weekly trend)
df['7D_MA'] = df['Rate_Cleaned'].rolling(window=7).mean()
# 30-day average (Monthly trend)
df['30D_MA'] = df['Rate_Cleaned'].rolling(window=30).mean()

# 4. VISUALIZE THE ECONOMIC STORY
plt.figure(figsize=(14, 7))
plt.plot(df.index, df['Rate_Cleaned'], label='Daily Rate (Raw)', alpha=0.3, color='gray')
plt.plot(df.index, df['7D_MA'], label='7-Day Moving Average', color='blue', linewidth=1.5)
plt.plot(df.index, df['30D_MA'], label='30-Day Moving Average (The Trend)', color='red', linewidth=2)

plt.title('Kenya Exchange Rate Analysis: Identifying the Signal in the Noise', fontsize=15)
plt.ylabel('USD/KES Exchange Rate')
plt.legend()
plt.grid(True, alpha=0.3)

# Save the visualization
plt.savefig('exchange_trend_analysis.png')
print("\n--- TIME-SERIES ANALYSIS COMPLETE ---")
print(f"Missing Values Fixed: {df['Exchange_Rate'].isnull().sum()}")
print("Visualization saved: 'exchange_trend_analysis.png'")
plt.show()

# CALCULATE VOLATILITY (30-Day Rolling Std Dev)
df['Volatility'] = df['Rate_Cleaned'].rolling(window=30).std()

# CREATE A TWO-PANEL PLOT
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 10), sharex=True)

# Top Panel: Price Trend
ax1.plot(df.index, df['Rate_Cleaned'], color='gray', alpha=0.3)
ax1.plot(df.index, df['30D_MA'], color='red', label='30D Trend')
ax1.set_title('USD/KES Price Momentum', fontsize=12)
ax1.legend()

# Bottom Panel: Volatility (The "Fear Gauge")
ax2.fill_between(df.index, df['Volatility'], color='purple', alpha=0.2)
ax2.plot(df.index, df['Volatility'], color='purple', label='30D Volatility')
ax2.set_title('Market Volatility (Rolling Std Dev)', fontsize=12)
ax2.legend()

plt.tight_layout()
plt.savefig('exchange_volatility_analysis.png')
print("Success: 'exchange_volatility_analysis.png' saved. Check the purple spikes!")
plt.show()

# 5. CALCULATE VOLATILITY (30-Day Rolling Std Dev)
df['Volatility'] = df['Rate_Cleaned'].rolling(window=30).std()

# 6. CREATE A TWO-PANEL PLOT
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 10), sharex=True)

# Top Panel: Price Trend
ax1.plot(df.index, df['Rate_Cleaned'], color='gray', alpha=0.3)
ax1.plot(df.index, df['30D_MA'], color='red', label='30D Trend')
ax1.set_title('USD/KES Price Momentum', fontsize=12)
ax1.legend()

# Bottom Panel: Volatility (The "Fear Gauge")
ax2.fill_between(df.index, df['Volatility'], color='purple', alpha=0.2)
ax2.plot(df.index, df['Volatility'], color='purple', label='30D Volatility')
ax2.set_title('Market Volatility (Rolling Std Dev)', fontsize=12)
ax2.legend()

plt.tight_layout()
plt.savefig('exchange_volatility_analysis.png')
print("Success: 'exchange_volatility_analysis.png' saved. Check the purple spikes!")
plt.show()