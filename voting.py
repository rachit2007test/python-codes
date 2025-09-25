def is_sorted(array):
    if i in range(len(array)-1):
        if array[i]>array[i+1]:
            return True
        return False
    

n=int(input())
array= list(map(int, input().split()))

print("true" if is_sorted(array)
      else "false")