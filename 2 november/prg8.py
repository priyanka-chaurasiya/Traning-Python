#list with membership operator

list1=[2,56,7,9,10]
s=int(input("Enter data to be search: "))
result= s in list1
if(result):
    print("Data found")
else:
    print("Data not found")

