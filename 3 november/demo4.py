#prg. for bubble sorting
a=[5,4,3,2,1]
print("before sorting")
print(a)
#for no. of rounds
for i in range(0,5):
    for j in range(0,5-1-i):  # data comparison
        if(a[j]>a[j+1]):
            temp=a[j]
            a[j]=a[j+1]
            a[j+1]=temp
print("after sorting")
print(a)