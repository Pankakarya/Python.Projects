import csv
students = [
    ("Asha",85),
    ("Ravi",78),
    ("Lalit",92)
]
with open("students.csv","w",newline="",encoding="utf-8")as f:
    writer = csv.writer(f)
    writer.writerow(["name","score"])
    writer.writerows(students)
    print("students.csv created")
    