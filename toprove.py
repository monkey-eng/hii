import json
try:
    with open("hell.json", "r") as f:
        hell = json.load(f)
except FileNotFoundError:
     hell = []
e = ""
while True: 
    name = input("name: ")
    score = int(input("score: "))
    entry = {"name": name, "score":score}
    hell.append(entry)
    idk = input("quit?")
    if(idk=="yes"):
        break
for q in hell:
    w = q["score"]
    if(w<=50):
        e = "C"
    if(w>50 and w<=80):
        e = "B"
    if(w>90):
        e = "A"
print(q["name"]+": "+str(q["score"])+e)
with open("hell.json", "w") as f:
    json.dump(hell, f)