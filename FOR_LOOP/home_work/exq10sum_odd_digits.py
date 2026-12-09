#  find the sum of odd digits in a number 

n = int(input("Enter the number :"))
odd_sum = 0
for i in str(n):
    if int(i) % 2 != 0:
        odd_sum += int(i)
print(odd_sum)