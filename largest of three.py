def largest_of_three(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
         return c

# test the function
a = 10
b = 20
c = 30
result = largest_of_three(a,b,c)
print("the largest of",a,",",b,"and",c,"is",result)