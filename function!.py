def remove_duplicates(lst):
    return list(set(lst))
a=[1,2,2,3,4,4,5,6,6]
result = remove_duplicates(a)
print("original list:",a)
print("new list with duplicates removed:",result)