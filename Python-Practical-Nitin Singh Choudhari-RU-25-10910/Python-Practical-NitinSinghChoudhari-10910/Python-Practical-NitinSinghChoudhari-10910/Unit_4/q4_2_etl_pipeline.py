# Name: Nitin Singh Choudhari
# Roll Number: RU-25-10910
# Unit: 4
# Question: 4.2

import csv
import json
import os
import xml.etree.ElementTree as ET
from html import escape

os.chdir(os.path.dirname(os.path.abspath(__file__)))

FIELDS = ["ID", "Name", "Branch", "Score", "Status"]
rows = [
    (1, "Aarav", "CSE", 82), (2, "Diya", "IT", 91), (3, "Kabir", "ECE", 48),
    (4, "Meera", "CSE", 76), (5, "Rohan", "IT", 55), (6, "Sara", "ECE", 88),
    (7, "Vivaan", "CSE", 39), (8, "Anaya", "IT", 67), (9, "Ishaan", "ECE", 73),
    (10, "Tara", "CSE", 95),
]

with open("students.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(FIELDS)
    for r in rows:
        writer.writerow([*r, "Pass" if r[3] >= 40 else "Fail"])

with open("students.csv", newline="") as f:
    records = list(csv.DictReader(f))
for r in records:
    r["Score"] = int(r["Score"])

scores = [r["Score"] for r in records]
groups = {}
for r in records:
    groups[r["Branch"]] = groups.get(r["Branch"], 0) + 1
summary = {"mean": sum(scores) / len(scores), "min": min(scores),
           "max": max(scores), "count_per_branch": groups}

THRESHOLD = 60
selected = [r for r in records if r["Score"] >= THRESHOLD]

with open("output.json", "w") as f:
    json.dump({"summary": summary, "records": selected}, f, indent=4)

root = ET.Element("students")
for r in selected:
    student = ET.SubElement(root, "student", id=r["ID"])
    for key in FIELDS[1:]:
        ET.SubElement(student, key.lower()).text = str(r[key])
ET.indent(root)
ET.ElementTree(root).write("output.xml", encoding="utf-8", xml_declaration=True)

head = "".join(f"<th>{k}</th>" for k in FIELDS)
body = "".join(
    "<tr>" + "".join(f"<td>{escape(str(r[k]))}</td>" for k in FIELDS) + "</tr>\n"
    for r in selected
)
with open("report.html", "w") as f:
    f.write(f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Student Report</title>
<style>table{{border-collapse:collapse}}td,th{{border:1px solid #555;padding:6px 14px}}
th{{background:#234;color:#fff}}</style></head>
<body><h2>Students scoring {THRESHOLD} or more</h2>
<table><tr>{head}</tr>
{body}</table></body></html>
""")

print("Summary:", summary)
print(f"{len(selected)} records exported to output.json, output.xml and report.html")
