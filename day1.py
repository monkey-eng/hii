print("lmao y m i doing ts!")
name = input("whats ur name?")
age = int(input("whats ur age"))
if age >= 18:
   print("damn")
else:
   print("skull"+name+"skull")

num1 = int(input("ur first num"))
num2 = int(input("ur second num"))

op = input("wt u wanna do")
if op == '+':
   print(num1+num2)
if op == '-' and num1>num2:
    print(num1-num2)
if op =='-' and num2>num1:
    print(num2-num1)
if op == '/' and num1>num2:
    print(num1/num2)
if op == '/' and num2>num1:
    print(num2/num1)
if op == '*':
    print(num1*num2)