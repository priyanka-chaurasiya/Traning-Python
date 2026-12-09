#list : search element linearly
list1=[2,56,7,9,10]
s=int(input("Enter data to be search: "))
found=0
n=len(list1)
for i in range(0,n):
    if(list1[i]==s):
        found=1
        break
if(found==1):
    print("Data found at",(i+1))
else:
    print("Data not found")