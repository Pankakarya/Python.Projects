import pandas as pd 

df = pd.DataFrame({
    "item":["pen","book","tea"],
    "price":[10,200,50]
})
print(pd)
print("Total:",df["price"].sum())
df.to_csv("item.csv",index=False)

