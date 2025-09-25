def is_sorted(arr):
    for i in range(len(arr) - 1):
        if arr[i] > arr[i + 1]:
            return False
    return True

# Read input
n = int(input())
arr = list(map(int, input().split()))

# Check and print the result
print("true" if is_sorted(arr) else "false")


    