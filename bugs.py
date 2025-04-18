import json
from datetime import datetime
try:
    with open("bugs.json", "r") as f:
        bugs = json.load(f)
except FileNotFoundError:
     bugs = []
for bug in bugs:
    if "time" not in bug:
        bug["time"] = "N/A"

while True:
        name = input("Enter a bug and to stop enter 'done' and to add 'add' and to delete 'delete'")
        if name.lower() == "done":
            break
        
        if name.lower() == "delete":
            dele = input("What u wanna delete? ")
            yee = False
            for c in bugs:
                if c["naam"]  == dele.lower():
                    bugs.remove(c)
                    print("removed")
        
        if name.lower() =="add":
            name = input("add it ")
            pri = input("Enter priority (high/mid/low): ").lower()
            ts = datetime.now().strftime("%y-%m-%d %H:%M:%S")
            bug = {"naam": name, "prio": pri, "time":ts}
            bugs.append(bug)
            pro_order = {"high":1, "mid":2, "low":3}

            bugs.sort(key=lambda b: pro_order[b["prio"]])

for b in bugs:
      print("["+b["prio"]+"]"+"["+b["naam"]+"]".ljust(25)+"["+b["time"]+"]")
with open("bugs.json", "w") as f:
    json.dump(bugs, f)
