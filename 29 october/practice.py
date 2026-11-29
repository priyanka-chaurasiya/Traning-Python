# n=int(input("Enter number: "))
# res=0
# temp=n
# while(n!=0):
#     a=n%10
#     res+=a**4
#     n//=10
# if(res==temp):
#     print("Number is an Armstrong number.")
# else:
#     print("Number is not an Armstrong number.")

#find number sum from 1 to n.

n=int(input("Enter number:"))

sum=0
for i in range(1,n+1):
    sum+=i
print("Sum from 1 to",n,"is",sum)

# II methode

n=int(input("Enter the limit:"))
sum=0
a=1
while(a<=n):
    sum+=a
    a+=1
print("sum=",sum)


