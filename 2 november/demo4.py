#insert():- add new element
a=[10,20,30,40,50,43,54,65]
print(a)
a.insert(2,25)  # Insert 25 at index 2
print(a)

a.remove(30)  # Remove element 30
# a.remove(11)  # Remove element 11 (if it exists) valueerror
print(a)

print(a.count(25))  # Count occurrences of 25
print(a)

a.clear()
print(a)
a.append(70)
a.append(80)
print(a)


