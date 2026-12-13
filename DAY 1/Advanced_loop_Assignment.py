#id = int(input("enter employee id"))
for i in range (1,51):
    if i%5 == 0:
        continue
    if i == 37:
        break
    if i>20:
        print(i)