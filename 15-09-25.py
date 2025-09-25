#pass
for number in range(1,4):
    if number==2:
        pass # do nothing when number is 2
    print("number:",number)

import array
numbers = array.array("i",[1,2,3,4,5])
print(numbers)

import array
float= array.array('f',[1.1,2.2,3.3])
print(float)

#accessing elements- indexing
import array
nums =array.array('i',[1,2,3,4,5,6,10])
print(nums[0])
print(nums[2])

#slicing array
import array
numm = array.array('i',[10,20,30,40,50])
print(numm[1:4])
print(numm[::-1])

# adding elements
import array
numss = array.array('i',[1,2,3])
numss.append(4)
print(numss)

#insert at specific index
nums.insert(1,10)
print(nums)

# removing element
nums.remove(10)
print(nums)

#remove elements by index
del nums[0]
print(nums)



