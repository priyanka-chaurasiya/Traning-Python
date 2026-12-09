#find duplicate element in list.
n=int(input("Enter number of elements: "))
l=[]
for i in range(n):
    elem=int(input("Enter element: "))
    l.append(elem)
print("List is: ", l)
dup=[]
for i in l:
    if(l.count(i)>1 and i not in dup):
        dup.append(i)
print("Duplicate elements are: ", dup)
