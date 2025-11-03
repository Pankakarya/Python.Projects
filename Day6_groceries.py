grocery = []
for i in range(3):
    item = input("fadd item {i+1}:")
    grocery.append(item)
print("your grocery list:")
for i, item in enumerate(grocery, start=1):
    print(i, item)
    