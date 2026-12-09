# find the sum of even digits in a number


n = int(input("Enter the number :"))
sum = 0
for i in str(n):
    if int(i) % 2 == 0:
        sum += int(i)
print(sum)