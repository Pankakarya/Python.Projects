expenses = []

while True:
    desc = input("Description (or 'q' to quit): ")
    if desc.lower() == 'q':
        break
    amt = float(input("Amount: "))
    expenses.append((desc, amt))

total = sum(a for _, a in expenses)
print("Total spent:", total)

with open("expenses.txt", "w", encoding="utf-8") as f:
    for d, a in expenses:
        f.write(f"{d},{a}\n")
print("Saved to expenses.txt")

