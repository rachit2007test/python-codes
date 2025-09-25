num= int(input("enter a number"))

sum=0

for i in range(1,11 ): 
    sum += i

    print("sum:",sum)

for i in range(1,11):
    print(f"{num} * {i} = { num * i }")




for i in range(1,11):
    print(num,"x",i, "=", num)

print("opposite")
for i in range(num,0,-1):
    print(i)

print("square: ", num*num)

