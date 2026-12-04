# generate_data.py
# Makes a SAMPLE (made-up) dataset and saves it as students.csv.
# The data is not from real students. It is only for learning.
import random

random.seed(42)  # same numbers every time we run the script

rows = []
for _ in range(60):
    hours = round(random.uniform(0, 10), 1)        # study hours per day
    attendance = random.randint(50, 100)           # attendance in percent
    noise = random.gauss(0, 4)                     # small random change
    score = 10 + 5 * hours + 0.35 * attendance + noise
    score = round(min(100, max(0, score)), 1)
    rows.append((hours, attendance, score))

with open("students.csv", "w") as f:
    f.write("study_hours,attendance,score\n")
    for hours, attendance, score in rows:
        f.write(f"{hours},{attendance},{score}\n")

print("Saved", len(rows), "rows to students.csv")
