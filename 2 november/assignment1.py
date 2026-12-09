#area calculate different choice shape
print("press 1 for circle")
print("press 2 for rectangle")
print("press 3 for triangle")
ch=int(input("enter your choice: "))
if(ch==1):
    r=float(input("enter radius: "))
    area=3.14*r*r
    print("area of circle is: ", area)
elif(ch==2):
    l=float(input("enter length: "))
    b=float(input("enter breadth: "))
    area=l*b
    print("area of rectangle is: ", area)
elif(ch==3):
    b=float(input("enter base: "))
    h=float(input("enter height: "))
    area=0.5*b*h
    print("area of triangle is: ", area)
else:
    print("invalid choice")