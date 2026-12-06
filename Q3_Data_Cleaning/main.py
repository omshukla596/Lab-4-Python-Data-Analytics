
import pandas as pd

n = int(input())

records = []

for i in range(n):
    category, value = input().split()

    records.append({
        "category": category,
        "value": value
    })

df = pd.DataFrame(records)

df["value"] = pd.to_numeric(df["value"], errors="coerce")

missing_count = df["value"].isna().sum()

df["value"] = df.groupby("category")["value"].transform(
    lambda x: x.fillna(x.mean())
)

print("Missing Values Filled:", missing_count)
print("Category Averages:")

averages = df.groupby("category")["value"].mean().sort_index()

for category, average in averages.items():
    print(f"{category}: {average:.2f}")

df.to_csv("Q3_Data_Cleaning/cleaned_data.csv", index=False)
