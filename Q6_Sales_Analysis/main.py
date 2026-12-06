
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

n = int(input())
records = []

for i in range(n):
    product, category, quantity, price = input().split()
    records.append({
        "Product": product,
        "Category": category,
        "Quantity": int(quantity),
        "UnitPrice": float(price)
    })

df = pd.DataFrame(records)

df["Revenue"] = df["Quantity"] * df["UnitPrice"]

total_revenue = df["Revenue"].sum()
product_revenue = df.groupby("Product")["Revenue"].sum()
highest_product = sorted(
    product_revenue.items(),
    key=lambda x: (-x[1], x[0])
)[0]

category_revenue = df.groupby("Category")["Revenue"].sum().sort_index()

print(f"Total Revenue: {total_revenue:.2f}")
print(f"Top Product: {highest_product[0]} ({highest_product[1]:.2f})")
print("Category Revenue:")

for category, revenue in category_revenue.items():
    print(f"{category}: {revenue:.2f}")

category_revenue.plot(kind="bar")
plt.title("Category Sales")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("Q6_Sales_Analysis/category_sales.png")
plt.close()

df.to_csv("Q6_Sales_Analysis/category_report.csv", index=False)
