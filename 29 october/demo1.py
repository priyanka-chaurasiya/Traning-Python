# find max among 3 numbers using ladder if.

a=int(input("Enter first number: "))
b=int(input("Enter second number: "))
c=int(input("Enter third number: "))

if (a>b and a>c):
    print("a is max")
elif(b>c):
    print("b is max")
else:
    print("c is max")