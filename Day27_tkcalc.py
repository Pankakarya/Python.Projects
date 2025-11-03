import tkinter as tk


def add():
    a = float(e1.get()); b = float(e2.get())
    res.set(str(a+b))

root = tk.Tk()
root.title("Adder")
e1 = tk.Entry(root); e1.pack()
e2 = tk.Entry(root); e2.pack()
res = tk.StringVar()

tk.Label(root,textvariable=res).pack()
tk.Button(root,text="add",command=add).pack()
root.mainloop()