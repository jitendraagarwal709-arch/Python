def common_elements(a,b):
    set_a=set(a)
    set_b=set(b)
    common=set_a& set_b
    return list(common)

a=[1,1,2,3,5,8,13,21,35,55,89]
b=[1,2,3,4,5,6,7,8,9,10,11,12,13]
result=common_elements(a,b)
print(result)
