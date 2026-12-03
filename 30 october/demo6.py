# prime number check.

n=int(input("enter any no.:"))
found=0

for i in range(2,n):
    if(n%i==0):
        found=1
        break
if(found==1):
    print("Not Prime No.")
else:
    print("prime no.")