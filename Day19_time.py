from datetime import datetime, timedelta
now = datetime.now()

print("Now:",now.strftime("%Y-%m-%d %H:%M:%S"))
print("in 7 days:",(now + timedelta(days=7)).date())
