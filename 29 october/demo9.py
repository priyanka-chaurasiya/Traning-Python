#find amstrong reverse any digit number.

# n=int(input("Enter number: "))
# res=0
# while(n!=0):
#     a=n%10
#     res=res*10+a
#     n=n//10

# print("reverse number is",res)


n=int(input("Enter number: "))
res=0
temp=n
print("before reverse number -",temp)
while(n!=0):
    a=n%10
    res=res*10+a
    n//=10
print("after reverse number -",res)