import json
dea = []
a = 0
tot = 0
while True:
    idk = input("quit?")
    if(idk == "yes"):
        break
    name = input("name: ")
    score = int(input("score: "))
    entry = {"name": name, "score": score}
    dea.append(entry)
    a = a+1  
for q in dea:
    w = q["score"]
    if (w>=50):
        print(q["name"]+": "+"pass")
    else:
        print("fail")
print("total entries: "+str(a))
for x in dea:
    tot = tot + x["score"]
avg = tot/a
print("avg: "+str(avg))