def binary_search(lst,target):
    low = 0
    high= len(lst)-1
    while low <= high:
        mid=(low + high) // 2
        if lst[mid] == target:
            return True
        elif lst(mid)< target:
            low=mid+1
        else:
            high = mid-1
            return False
        # test the function
a=[1,2,3,4,5,6,7,8,9]
target = 5
result = binary_search(a,target)
print("list",a)
print("Target",target)
print("Is target in list?,result")