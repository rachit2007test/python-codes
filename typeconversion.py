#list-tuple
mylist=[1,2,3,4]
mytuple=tuple(mylist)
print(mytuple)
print(type(mytuple))


#tuple--list
mtuple=(5,6,7)
mlist=list(mtuple)
print(mlist)
print(type(mlist))


#list--set
lest=[1,2,2,3,3,4]
set=set(lest)
print(set)
print(type(set))

# set--list
my_list = list(set)
print(my_list)
print(type(my_list))


#dictionary--list of keys
student={'name':'john','age':20,'grade':'a'}
key_list= list(student.keys())
print(key_list)

#dictionary--list of values
values_list = list(student.values())
print(values_list)

#dictionary--list of iteams
items_list=list(student.items())
print(items_list)











while True:
    name = input("enter your name to stop: ")
    if name == 'hi':
        print("logined")
        break  
    else:
         print("try again")
