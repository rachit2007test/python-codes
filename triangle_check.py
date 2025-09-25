s1 = int(input("size of first side: "))
s2 = int(input("size of second side: "))
s3 = int(input("size of three side: "))

if s1==s2==s3:
    print("equalateral triangle")
elif s1==s2!=s3:
    print("isolated triangle")
elif s1!=s2==s3:
    print("isolated triangle")
else:
    print("scaler triangle")
