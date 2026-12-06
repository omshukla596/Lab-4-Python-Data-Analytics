
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

n = int(input())

records = []

for i in range(n):
    label, sales = input().split()
    records.append({
        "Label": label,
        "Sales": float(sales)
    })

df = pd.DataFrame(records)

# Total sales
total_sales = df["Sales"].sum()

# Highest sales (first record wins in case of tie)
highest_index = df["Sales"].idxmax()
highest_label = df.loc[highest_index, "Label"]
highest_value = df.loc[highest_index, "Sales"]

print(f"Total Sales: {total_sales:.2f}")
print(f"Highest Sales: {highest_label} ({highest_value:.2f})")

# Matplotlib line chart
plt.figure(figsize=(8, 5))
plt.plot(df["Label"], df["Sales"], marker="o")
plt.title("Sales Line Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("Q4_Visualization/sales_line.png")
plt.close()

# Seaborn bar chart
plt.figure(figsize=(8, 5))
sns.barplot(data=df, x="Label", y="Sales")
plt.title("Sales Bar Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("Q4_Visualization/sales_bar.png")
plt.close()
