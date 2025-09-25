
#multiplication
a1=int(input("frist number:"))
b1= int(input("second number:"))

def mul(a,b):
    return a*b
result = mul(a1,b1)
print(result)

# even or odd


n = int(input("enter a number:"))
def is_even(n):
    if n %2==0:
     print("even")
    else:
        print("odd")
is_even(n)

# factorial
n1= int(input("enter a number"))
def factorial(n):
    result = 1
    for i in range(1, n+1):
         result *= i
    return result
print(factorial(n1))


# write a function largest of three (a,b,c)
num1=int(input("frist number:"))
num2=int(input("second number:"))
num3=int(input("third number:"))
def largest_of_three(a,b,c):
    if a>=b and a>=c:
        return a
    elif b>=a and b>=c:
        return b
    else:
        return c 
print (largest_of_three(num1,num2,num3))



# reverse string
str= input("enter string: ")
def reverse_string(s):
    return s[::-1]
print(reverse_string(str))


# vowles

def count_vowels(word):
    vowels = "aeiouAEIOU"
    count=0
    for char in word:
        if char in vowels:
            count += 1
    return count
print(count_vowels("appalalalakikifrghijijka"))


# square
def square(x):
    return x * x
number = [1,2,3,4,5,80]
squared = list(map(square, number))
print(squared)


# fliter
def is_even(x):
    return x%2==0
numbers = [1,2,3,4,5,6]
even_number = list(filter(is_even,numbers))
print(even_number)


#reduce(adding)
from functools import reduce
def add(x,y):
    return x+y
number = [1,2,3,4,5]
sum_numbers = reduce(add, number)
print(sum_numbers)