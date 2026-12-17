# Name: Nitin Singh Choudhari
# Roll Number: RU-25-10910
# Unit: 1
# Question: 1.3

def grade(p):
    if p >= 90:
        return "A"
    elif p >= 75:
        return "B"
    elif p >= 60:
        return "C"
    elif p >= 40:
        return "D"
    return "F"


def read_int(prompt, low, high):
    while True:
        try:
            value = int(input(prompt))
            if low <= value <= high:
                return value
        except ValueError:
            pass
        print(f"Enter a whole number from {low} to {high}.")


n = read_int("Number of students (1-100): ", 1, 100)
records = ()
for i in range(n):
    print(f"\nStudent {i + 1}")
    roll = input("Roll no: ").strip()
    name = input("Name: ").strip()
    marks = tuple(read_int(f"Marks of subject {s} (0-100): ", 0, 100) for s in range(1, 5))
    records += ((roll, name, marks),)

results = ()
print(f"\n{'Roll':<10}{'Name':<15}{'Total':>7}{'%':>8}{'Grade':>7}")
for roll, name, (m1, m2, m3, m4) in records:
    total = m1 + m2 + m3 + m4
    percent = total / 4
    results += ((name, percent),)
    print(f"{roll:<10}{name:<15}{total:>7}{percent:>8.2f}{grade(percent):>7}")

ranked = tuple(sorted(results, key=lambda r: r[1], reverse=True))
print(f"\nTopper: {ranked[0][0]} ({ranked[0][1]:.2f}%)")
print(f"Lowest scorer: {ranked[-1][0]} ({ranked[-1][1]:.2f}%)")

for s in range(4):
    total = 0
    for _, _, marks in records:
        total += marks[s]
    print(f"Subject {s + 1} average: {total / n:.2f}")

passed = 0
for _, _, marks in records:
    if min(marks) >= 40:  # pass mark is 40 in every subject
        passed += 1
print("Students passing all subjects:", passed)
print("Ranking:", tuple(name for name, _ in ranked))
