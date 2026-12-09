# fint the sum of digits of a number 

n = int(input("Enter the number :"))
sum = 0
for i in str(n):
    sum += int(i)
print(sum)