import random
import pandas as pd
import numpy as np
import math


def generate_data(n):
    records = []
    for i in range(1, n + 1):
        marks = random.randint(0, 100)
        attendance = random.randint(0, 100)
        assignment = random.randint(0, 50)
        perf = (marks * 0.6 + assignment * 0.4) * math.log(attendance + 1)
        records.append((i, marks, attendance, assignment, perf))
    return records


def classify_students(data):
    categories = {"At Risk": [], "Average": [], "Good": [], "Top Performer": []}

    for rec in data:
        sid, marks, attendance, _, _ = rec

        if marks < 40 or attendance < 50:
            categories["At Risk"].append(sid)
        elif 40 <= marks <= 70:
            categories["Average"].append(sid)
        elif 70 < marks <= 90:
            categories["Good"].append(sid)
        else:
            if attendance > 80:
                categories["Top Performer"].append(sid)

    return categories


def analyze_data(data):
    df = pd.DataFrame(data, columns=["ID", "Marks", "Attendance", "Assignment", "Perf_Index"])

    marks = df["Marks"].values

    mean = np.mean(marks)
    median = np.median(marks)
    std = np.std(marks)
    max_m = np.max(marks)

    corr = np.corrcoef(df["Marks"], df["Attendance"])[0][1]

    min_m = np.min(marks)
    max_val = np.max(marks)
    df["Normalized"] = [(x - min_m) / (max_val - min_m) for x in marks]

    if std < 15 and len(df[(df["Marks"] > 90) & (df["Attendance"] > 80)]) >= 2:
        insight = "Stable Academic System"
    elif len(df[df["Attendance"] < 50]) > 3:
        insight = "Critical Attention Required"
    else:
        insight = "Moderate Performance"

    return df, mean, median, std, max_m, corr, insight


n = int(input("Enter your roll number last digit: "))

data = generate_data(n)
cat = classify_students(data)
df, mean, median, std, max_m, corr, insight = analyze_data(data)

print("\n--- DataFrame Table ---")
print(df)

print("\n--- Categorized Dictionary ---")
print(cat)

print("\n--- Statistical Summary ---")
print("Mean:", mean)
print("Median:", median)
print("Standard Deviation:", std)
print("Correlation:", corr)

print("\n--- Tuple Output ---")
print((mean, std, max_m))

print("\n--- Final System Insight ---")
print(insight)
