# odd / even no. from 1 to n.

n= int(input("enter the limit:"))
for i in range(1,n+1):
    if(i%2!=0):
        print("odd no.-",i)
    else:
        print("even no.-",i)