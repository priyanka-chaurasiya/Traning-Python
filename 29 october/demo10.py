#find for  palindrome number.

n=int(input("Enter any number: "))
res=0
temp=n
print("before reverse number -",temp)
while(n!=0):
    a=n%10
    res=res*10+a
    n//=10
if(res==temp):
    print("Number is a palindrome number.")
else:
    print("Number is not a palindrome number.")