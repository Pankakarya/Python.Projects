# add, list, done
import sys, json
fn = "todo.json"

try:
    with open(fn) as f:
        todos = json.load(f)
except:
    todos = []

cmd = sys.argv[1] if len(sys.argv) > 1 else "list"

if cmd == "list":
    for i, t in enumerate(todos, 1):
        print(i, t)

elif cmd == "add":
    todos.append(" ".join(sys.argv[2:]))
    with open(fn, "w") as f:
        json.dump(todos, f)
    print("Added")

elif cmd == "done":
    idx = int(sys.argv[2]) - 1
    todos.pop(idx)
    with open(fn, "w") as f:
        json.dump(todos, f)
    print("removed")
