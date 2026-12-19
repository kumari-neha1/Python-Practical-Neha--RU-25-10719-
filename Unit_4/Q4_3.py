# Name: KUMARI_NEHA
# Roll No: RU-25-10719
# Unit: 4
# Question: 4.3

import numpy as np

a = np.random.randint(50, 500, 120)

b = a.reshape(30, 4)
c = a.reshape(3, 10, 4)

print("30 x 4 Matrix:\n", b)
print("\nWeekly View:\n", c)

print("\nRow Sum:", b.sum(axis=1))
print("Column Sum:", b.sum(axis=0))

print("Row Mean:", b.mean(axis=1))
print("Column Mean:", b.mean(axis=0))

print("Standard Deviation:", b.std(axis=0))
print("Maximum Index:", b.argmax(axis=0))

print("\nFirst Week:\n", c[0])
print("First Store:", b[:, 0])

threshold = np.percentile(b, 90)
print("Outliers:", b[b > threshold])

# Broadcasting
share = b / b.sum(axis=1, keepdims=True) * 100
print("Percentage Share:\n", share)

# Replace invalid value with median
b = b.astype(float)
b[0, 0] = np.nan

median = np.nanmedian(b, axis=0)
b = np.where(np.isnan(b), median, b)

print("After replacing invalid value:\n", b)