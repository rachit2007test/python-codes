num = int(input("electric units consumed: "))

if num<=100:
    print(" 5rs per unit ; ")
    print(" Total bill amount should be paid: ", num*5 ,"rs")
elif num<=200:
    print(" 7rs per unit ; ")
    print("Final pay the total bill: ", num*7, "rs")
else:
    print("10rs per unit")
    print("Final pay the total bill: ", num*10, "rs")
    
    