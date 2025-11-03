note = input("write a short note about today")
with open("journal.txt","a",encoding="utf-8") as f:
    f.write(note + "\n")
    print("saved to journal.txt")
