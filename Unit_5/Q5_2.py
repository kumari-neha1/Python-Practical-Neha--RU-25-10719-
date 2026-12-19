# Name: KUMARI_NEHA
# Roll No: RU-25-10719
# Unit: 5
# Question: 5.2

import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": [f"Student_{i}" for i in range(1, 21)],
    "Maths": [78,65,88,92,55,73,81,69,95,60,84,77,58,90,71,66,86,83,75,89],
    "Python": [82,70,91,85,60,76,88,72,94,64,80,79,62,92,74,68,89,83,77,90],
    "Statistics": [75,68,86,90,58,72,84,70,93,61,82,76,57,88,73,65,87,80,74,91],
    "Networks": [80,72,89,87,62,75,85,71,96,66,83,78,60,91,76,69,88,82,79,92],
    "English": [77,74,85,89,65,79,82,73,90,68,86,80,63,87,78,71,84,81,76,88]
}

df = pd.DataFrame(data)

subjects = ["Maths", "Python", "Statistics", "Networks", "English"]

df["Total"] = df[subjects].sum(axis=1)

df["Percentage"] = df["Total"] / 5

def grade(p):
    if p >= 90:
        return "A"
    elif p >= 80:
        return "B"
    elif p >= 70:
        return "C"
    elif p >= 60:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(grade)

print(df)

print("\nSubject Averages:")
print(df[subjects].mean())

# Bar Chart
avg = df[subjects].mean()

plt.figure(figsize=(8, 5))
bars = plt.bar(subjects, avg, label="Average Marks")
plt.bar_label(bars)
plt.title("Average Marks per Subject")
plt.ylabel("Marks")
plt.legend()
plt.grid(axis="y")
plt.tight_layout()
plt.savefig("bar_chart.png", dpi=300)
plt.show()

# Pie Chart
counts = df["Grade"].value_counts()

plt.figure(figsize=(7, 5))
plt.pie(counts, labels=counts.index, autopct="%1.1f%%",
        explode=[0.1 if x == counts.max() else 0 for x in counts])
plt.title("Grade Distribution")
plt.legend()
plt.tight_layout()
plt.savefig("pie_chart.png", dpi=300)
plt.show()

# Histogram
plt.figure(figsize=(8, 5))
plt.hist(df["Percentage"], bins=6, edgecolor="black", label="Students")
plt.title("Percentage Distribution")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.legend()
plt.grid(axis="y")
plt.tight_layout()
plt.savefig("histogram.png", dpi=300)
plt.show()

df.to_csv("student_performance.csv", index=False)

print("All charts saved successfully!")