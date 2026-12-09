# find the sum of squares from 1 to n

n = int(input("Enter the number :"))
i = 1
square = 0
sum = 0
while(i <= n):         
    square = i ** 2
    sum += square              
    i += 1              
print(sum)