b = True
a = int(input("no. "))
if(a%2==0):
    print("even")
else:
    print("odd")
if(a>0):
    print("positive")
else:
    print("negative")
c = 0
for i in range(2,a):
    if(a%i==0):
        b = False
if(b):
    print("not prime")
else:
    print("prime")