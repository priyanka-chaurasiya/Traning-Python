#wap to find diff-diff area using menu driven program.
print("1. Area of Circle")
print("2. Area of Rectangle")
print("3. Area of Triangle")
print("4. Area of Square")  
ch=int(input("Enter your choice: "))
if(ch==1):
    r=float(input("Enter radius: "))
    area=3.14*r*r
    print("Area of Circle is: ", area)
elif(ch==2):
    l=float(input("Enter length: "))
    b=float(input("Enter breadth: "))
    area=l*b
    print("Area of Rectangle is: ", area)
elif(ch==3):
    b=float(input("Enter base: "))
    h=float(input("Enter height: "))
    area=0.5*b*h
    print("Area of Triangle is: ", area)
elif(ch==4):
    s=float(input("Enter side: "))
    area=s*s
    print("Area of Square is: ", area)
    
