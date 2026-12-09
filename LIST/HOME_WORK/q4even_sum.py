# find the sum of all even  numbers between 1 and N
# 10-20 = 90

n = 10
sum = 0
for i in range(10,21):
    if i % 2 == 0:
        sum += i
print(sum)