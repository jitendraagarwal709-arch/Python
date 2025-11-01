def print_fibonacci(n):
    a,b = 0,1
    for i in range(n):
        print(a, end="")
        a,b = b, a+b
        print()
n= int(input("Enter the number of fibonacci numbers to print:"))
print_fibonacci(n)