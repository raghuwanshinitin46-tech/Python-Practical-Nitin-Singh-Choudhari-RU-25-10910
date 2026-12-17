# Name: Nitin Singh Choudhari
# Roll Number: RU-25-10910
# Unit: 5
# Question: 5.2

import os

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

os.chdir(os.path.dirname(os.path.abspath(__file__)))

subjects = ["Maths", "Physics", "Chemistry", "English", "Python"]
rng = np.random.default_rng(42)
ability = rng.normal(68, 15, size=(25, 1))
marks = np.clip(ability + rng.normal(0, 8, size=(25, 5)), 30, 100).round().astype(int)

df = pd.DataFrame(marks, columns=subjects)
df.insert(0, "Student", [f"Student_{i:02d}" for i in range(1, 26)])
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)
df["Grade"] = pd.cut(df["Percentage"], bins=[0, 40, 60, 75, 90, 101],
                     labels=["F", "D", "C", "B", "A"], right=False)
averages = df[subjects].mean()
print(df.to_string(index=False))
print("\nSubject averages:\n", averages)

# (a) Bar chart
plt.figure(figsize=(8, 5))
bars = plt.bar(subjects, averages, label="Average marks",
               color=["#4c72b0", "#dd8452", "#55a868", "#c44e52", "#8172b3"])
plt.bar_label(bars, fmt="%.1f")
plt.title("Average Marks per Subject")
plt.ylabel("Marks")
plt.ylim(0, 100)
plt.grid(axis="y", alpha=0.4)
plt.legend()
plt.savefig("bar_chart.png", dpi=300, bbox_inches="tight")
plt.close()

# (b) Pie chart
counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"])
counts = counts[counts > 0]
plt.figure(figsize=(7, 6))
explode = [0.1] + [0] * (len(counts) - 1)  # explode the top grade slice
wedges, *_ = plt.pie(counts, labels=counts.index, autopct="%1.1f%%",
                     explode=explode, startangle=90)
plt.title("Grade Distribution")
plt.legend(wedges, counts.index, title="Grade", loc="upper left", bbox_to_anchor=(1, 1))
plt.savefig("pie_chart.png", dpi=300, bbox_inches="tight")
plt.close()

# (c) Histogram
plt.figure(figsize=(8, 5))
plt.hist(df["Percentage"], bins=8, color="#4c72b0", edgecolor="black", label="Students")
plt.title("Distribution of Overall Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of students")
plt.grid(axis="y", alpha=0.4)
plt.legend()
plt.savefig("histogram.png", dpi=300, bbox_inches="tight")
plt.close()
print("Charts saved.")
