
import pandas as pd

n = int(input())
records = []

for i in range(n):
    name, m1, m2, m3, attendance = input().split()
    records.append({
        "Name": name,
        "Subject1": float(m1),
        "Subject2": float(m2),
        "Subject3": float(m3),
        "Attendance": float(attendance)
    })

df = pd.DataFrame(records)

df["Average"] = df[["Subject1", "Subject2", "Subject3"]].mean(axis=1)

class_average = df["Average"].mean()
topper_index = df["Average"].idxmax()
topper_name = df.loc[topper_index, "Name"]

passed = df[
    (df["Subject1"] >= 40) &
    (df["Subject2"] >= 40) &
    (df["Subject3"] >= 40) &
    (df["Attendance"] >= 75)
]

failed = df[~df.index.isin(passed.index)]

print(f"Class Average: {class_average:.2f}")
print(f"Topper: {topper_name}")
print(f"Total Passed: {len(passed)}")
print("Failed Students:")

if failed.empty:
    print("None")
else:
    for name in failed["Name"]:
        print(name)

df.to_csv("Q5_Student_Analytics/student_report.csv", index=False)
