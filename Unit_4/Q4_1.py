# Name: KUMARI_NEHA
# Roll No: RU-25-10719
# Unit: 4
# Question: 4.1

from collections import Counter
from datetime import datetime
import re

logs = [
    "INFO Server started",
    "INFO User login",
    "WARNING Memory high",
    "ERROR Database failed",
    "INFO Request processed",
    "INFO Backup completed",
    "WARNING Disk space low",
    "ERROR File not found",
    "INFO Server running",
    "INFO User logout",
    "WARNING CPU usage high",
    "ERROR Connection failed",
    "INFO Cache refreshed",
    "INFO Login successful",
    "WARNING Network slow",
    "ERROR Permission denied",
    "INFO Report generated",
    "INFO Backup completed",
    "WARNING Storage low",
    "ERROR Service unavailable"
]

with open("server.log", "w") as f:
    for i, log in enumerate(logs):
        f.write(f"2026-12-19 09:{i:02d}:00 {log}\n")

with open("server.log", "r") as f:
    data = f.read()

lines = data.splitlines()

words = re.findall(r"\b\w+\b", data.lower())
count = Counter(words)

print("Total Lines:", len(lines))
print("Total Words:", len(words))
print("Total Characters:", len(data))

for level in ["INFO", "WARNING", "ERROR"]:
    print(level, ":", data.count(level))

print("Top 5 Words:", count.most_common(5))

with open("report.txt", "w") as f:
    f.write("LOG ANALYSIS REPORT\n")
    f.write(f"Lines: {len(lines)}\n")
    f.write(f"Words: {len(words)}\n")
    f.write(f"Characters: {len(data)}\n")
    f.write(str(count.most_common(5)))

with open("audit.txt", "a") as f:
    f.write("Executed: " + str(datetime.now()) + "\n")

print("Files created successfully")