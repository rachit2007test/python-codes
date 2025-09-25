
colours= ('black','red','green','blue','pink')
print(colours)

print(colours[0])  #frist colour
print(colours[-1])  #last colour

colours[1]
print(colours)



# check if an element exists
if 'black' in colours:
    print("black are in the list")
else:
    print("black are not in list")


# tuple indexing
fruits= ('apple','banana','mango','orange','grapes')

print(fruits[1])
print(fruits[2])
print(fruits[-1])
print(fruits[-2])


# slicing:
# slicing helps extract multiple elements at once using start:stop:step.
#slicing from index 1 to 3( does not include index 3 )

print(fruits[:3]) # slice from beginning up to index 3
print(fruits[2:]) # slice from index 2 to end
print(fruits[1:3])
print(fruits[::2])# alternative
print(fruits[::-1]) 

index_apple = fruits.index('apple')
print(index_apple)
