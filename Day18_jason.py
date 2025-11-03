import json


data = {"name":"Lalit","role":"Director"}
with open("data.json","w",encoding="utf-8") as f:
    json.dump(data, f)

with open("data.json",encoding="utf-8") as f:
    d = json.load(f)
print(d)
