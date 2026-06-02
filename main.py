import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("data/sales.csv")

print("Original Data:")
print(df)

# Clean data
df.drop_duplicates(inplace=True)

# Fix missing values safely
df['Sales'] = df['Sales'].fillna(df['Sales'].mean())

# Convert type
df['Sales'] = df['Sales'].astype(float)

# Create Month column if not proper
if "Month" not in df.columns:
    df["Month"] = pd.to_datetime(df["Date"]).dt.month

# Report
report = df.groupby("Month")["Sales"].sum().reset_index()

print("\nReport:")
print(report)

# Plot
plt.plot(report["Month"], report["Sales"], marker="o")
plt.title("Monthly Sales Report")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid()
plt.show()

# 💡 IMPORTANT FIX (SAFE SAVE PATH)
df.to_csv("output/cleaned_data.csv", index=False)
report.to_csv("output/report.csv", index=False)

print("\n✅ Files saved in output folder!")


