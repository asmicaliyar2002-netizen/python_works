# find the sum of odd digits in a number
n = 58391
sum = 0
for i in str(n):
    if int(i) % 2 != 0:
        sum += int(i)
print("sum of odd numbers = ",sum)