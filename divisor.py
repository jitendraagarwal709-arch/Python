num=int(input("enter your number:"))
divisors = []
for i in range(1,num + 1):
    if num % i == 0:
       divisors.append(i)

print("the divisors of ",num,"are:")
print(divisors)
              
              