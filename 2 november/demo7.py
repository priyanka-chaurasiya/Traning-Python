#prg. for dynamic list
a=[] #empty list
n=int(input("Enter the limit: "))
for i in range(0,n):
    data=int(input("Enter new data: "))
    a.append(data)
print("list all data")
print(a)