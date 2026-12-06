
import pandas as pd

n = int(input())

records = []

for i in range(n):
    name, marks, attendance = input().split()

    records.append({
        "Name": name,
        "Marks": int(marks),
        "Attendance": float(attendance)
    })

df = pd.DataFrame(records)

eligible = df[
    (df["Marks"] >= 60) &
    (df["Attendance"] >= 75)
]

eligible = eligible.sort_values(
    by=["Marks", "Name"],
    ascending=[False, True]
)

if eligible.empty:
    print("No Eligible Students")
else:
    print("Eligible Students:")
    print(eligible.to_string(index=False))

print("Total Eligible:", len(eligible))
