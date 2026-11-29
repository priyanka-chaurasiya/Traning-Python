#prg. for different - different arithmetic operations.

print("press 1 for addition")
print("press 2 for sub")
print("press 3 for multiple")
print("press 4 for div.")

ch=int(input("Enter your choice:"))
a=int(input("Enter first number:"))
b=int(input("Enter second number:"))
c=int(input("Enter third number:"))
d=int(input("Enter fouth number"))

if(ch==1):
    c=a+b
    print("sum=",c)
if(ch==2):
    c=a-b
    print("sub=",c)
if(ch==3):
    c=a*b
    print("multiple=",c)
if(ch==4):
    c=a/b
    print("div=",c)