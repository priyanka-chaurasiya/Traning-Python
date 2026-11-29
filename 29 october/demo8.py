# find number asmstrong number.

# n=int(input("Enter number: "))
# temp=n
# sum=0
# while(temp>0):
#     digit=temp%10
#     sum+=digit**3
#     temp//=10

# if(n==sum):
#     print(n,"is an Armstrong number.")
# else:
#     print(n,"is not an Armstrong number.")


n=int(input("Enter number: "))
res=0
temp=n
while(n!=0):
    a=n%10
    res+=a**3
    n//=10
if(res==temp):
    print("Number is an Armstrong number.")
else:
    print("Number is not an Armstrong number.")
