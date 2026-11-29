#print sum of given sreies
# 1/1+1/2+..............1/n   
n = int(input("Enter the number of terms: "))
sum = 0
for i in range(1, n + 1):
    sum += 1 / i
print("Sum of the series is:", sum)
