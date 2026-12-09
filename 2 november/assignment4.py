#find even/odd no. in list.
n=int(input("Enter number of elements: "))
l=[]
for i in range(n):
    elem=int(input("Enter element: "))
    l.append(elem)
print("List is: ", l)
even=[]
odd=[]
for i in l:
    if(i%2==0):
        even.append(i)
    else:
        odd.append(i)
print("Even numbers are: ", even)
print("Odd numbers are: ", odd)