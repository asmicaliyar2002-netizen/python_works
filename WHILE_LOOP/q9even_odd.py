# difference between sum of even numbers and odd numbers from  1 to n

n = int(input("Enter the number : "))
i = 1
even_sum = 0
odd_sum = 0
difference = 0
while (i <= n):
    if i % 2 == 0:
        even_sum +=i
    else:
        odd_sum += i
    i += 1
print(f"difference = {even_sum - odd_sum}")
#print(f"difference is {difference}")