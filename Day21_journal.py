import json,datetime
entry=input("write today's note:")
record={"date":str(datetime.date.today()),"note":entry}
try:
    with open("journal.json","r", encoding="utf-8") as f:
        data=json.load(f)
except FileNotFoundError:
    data=[]
data.append(record)
with open("journal.json","w",encoding="utf-8") as f:
    json.dump(data,f, indent=2)
print("saved")
