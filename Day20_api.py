import requests
res = requests.get("https://api.agify.io?name=lalit")
print("status:",res.status_code)
print(res.json())
