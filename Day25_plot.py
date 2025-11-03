import matplotlib.pyplot as plt
months = ["jan","feb","mar","apr"]
sales = [100,150,120,170]
plt.plot(months,sales)
plt.title("monthly,sales")
plt.xlabel("sales")
plt.ylabel("sales")
plt.savefig("sales.png")
plt.show()