#collection data type

fruits = ['grapes','jam','apple', 'mango']

fruits[1]='avacado' 
 #changing an element
print(fruits)

fruits.remove('apple')   #removing of element
fruits.append('orange')   #adding of element
print(fruits)


print(fruits[1])  #supperate element

print(fruits[0])  #frist fruit
print(fruits[-1])  #last fruit


num = [2,4,6,8,0]

num.sort()
print(num)



# check if an element exists
if 'grapes' in fruits:
    print("grapes are in the list")
else:
    print("grapes are not avalable in list")


