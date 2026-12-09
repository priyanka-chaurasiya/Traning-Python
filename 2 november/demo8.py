list=[2,56,7,97,10]
print(list)
max=list[0]  #max=2
for i in range(0,len(list)):
    if(list[i]>max):
        #if(56>2)
        max=list[i]
        #if(97>56)
        max=list[i]
print("Maximum element is:", max)




#min
list=[2,56,7,97,10]
print(list)
min=list[0]  #min=2
for i in range(0,len(list)):
    if(list[i]<min):
        #if(56<2)
        min=list[i]
        #if(97<56)
        min=list[i]
print("Minimum element is:", min)





#find min. and max.
list=[2,56,7,97,10]
max=list[0]
min=list[0]
for i in range(0,len(list)):
    if(list[i]>max):
        max=list[i]
    if(list[i]<min):
        min=list[i]
print("Maximum element is:", max)
print("Minimum element is:", min)