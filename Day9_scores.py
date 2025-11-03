scores = []
for i in range(5):
    s = float(input(f"scores{i+1}:"))
    scores.append(s)
    print("Average:",sum(scores)/len(scores))
    t = tuple(scores)
    print("As tuple:",t)

