# get the sum of even and odd numbers upto n

n = int(input("Enter the number :"))
i = 1
even_sum = 0
odd_sum = 0
while(i <= n):
    if i % 2 == 0:
        even_sum += i
    else:
        odd_sum += i
    i += 1
print(even_sum,odd_sum) 