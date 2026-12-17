# Name: Nitin Singh Choudhari
# Roll Number: RU-25-10910
# Unit: 4
# Question: 4.1

import os
from collections import Counter
from datetime import datetime, timedelta

os.chdir(os.path.dirname(os.path.abspath(__file__)))

messages = [
    ("INFO", "User login successful"),
    ("INFO", "File uploaded successfully"),
    ("WARNING", "Disk usage above 80 percent"),
    ("ERROR", "Database connection failed"),
    ("INFO", "User logout successful"),
]

# 'w' mode creates a fresh sample log of 25 lines
with open("server.log", "w") as f:
    start = datetime(2026, 12, 1, 9, 0, 0)
    for i in range(25):
        level, text = messages[(i * 3 + i // 5) % len(messages)]
        stamp = start + timedelta(minutes=7 * i)
        f.write(f"{stamp:%Y-%m-%d %H:%M:%S} {level} {text}\n")

with open("server.log", "r") as f:
    lines = f.readlines()

levels = Counter(line.split()[2] for line in lines)
words = Counter(w.lower() for line in lines for w in line.split()[3:] if w.isalpha())

report = [
    "SERVER LOG REPORT",
    f"Total lines: {len(lines)}",
    f"Total words: {sum(len(line.split()) for line in lines)}",
    f"Total characters: {sum(len(line) for line in lines)}",
]
report += [f"{level}: {levels[level]}" for level in ("INFO", "WARNING", "ERROR")]
report.append("Top 5 words in messages:")
report += [f"  {word}: {count}" for word, count in words.most_common(5)]

with open("report.txt", "w") as f:
    f.write("\n".join(report) + "\n")

# 'a' mode keeps earlier audit entries
with open("audit.txt", "a") as f:
    f.write(f"Script executed at {datetime.now():%Y-%m-%d %H:%M:%S}\n")

print("\n".join(report))
