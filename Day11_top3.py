marks = [int(x)for x in input("Enter marks seperated by space:").split()]
sorted_marks=sorted(marks, reverse=True)
print("top 3:",sorted_marks[:3])
