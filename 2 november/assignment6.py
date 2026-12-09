#find sum and product of list element.
n=int(input("Enter number of elements: "))
l=[]    
for i in range(n):
    elem=int(input("Enter element: "))
    l.append(elem)
    
sum=0
product=1
for i in l:
    sum+=i
    product*=i
print("Sum of list elements is: ", sum)
print("Product of list elements is: ", product)