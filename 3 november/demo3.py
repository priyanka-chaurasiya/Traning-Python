#list all operation 
import sys
student=[]  #emoty list
while True:
    print("1 for add record")
    print("2 for display record")
    print("3 for clear record")
    print("4 for length of record")
    print("5 for delete last record")
    print("0 for exit")
    ch=int(input("enter your choice:"))
    if(ch==1):
        rollno=int(input("enter roll no.:"))
        name=input("enter name")
        marks=int(input("enter marks:"))
        x=[rollno,name,marks]
        student.append(x)
        print("record added")
    elif(ch==2):
        for x in student:
            print(x)
    elif(ch==3):
        for x in student:
            print(x)
    elif(ch==0):
        sys.exit()
    else:
        print("Invalid Choice")