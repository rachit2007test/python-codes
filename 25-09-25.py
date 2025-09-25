# handling zero division error
try:
    X=10/0
except ZeroDivisionError:
    print("X cannot divide by zero")
finally:
    print("program ended")



# multiple exeptions
try:
    num=int("abc")
    result= 10/0
except ValueError:
    print("X invalid number")
except ZeroDivisionError:
    print("X cannot divide by zero")
finally:
    print("Done")

#catch any exception
try:
    f= open("data.txt")
except Exception as e:
    print("error=",e)
finally:
    print("file handling attempted")
