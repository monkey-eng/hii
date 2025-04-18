import json
dem = []
while True:    
    name = input("name: ")
    score = input("score: ")
    score = int(score)
    if(score<=50):
        q = 'C'
    if(score>50 and score<=90):
        q = 'B'
    if(score>90):
        q = 'A'
    entry = {"name": name, "score": score, "grade": q}
    dem.append(entry)
    idk = input("quit?")
    if (idk== "yes"):
        break
with open("dem.json", "w") as f:
    json.dump(dem, f)