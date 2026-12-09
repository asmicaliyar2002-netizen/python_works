n = int(input("Enter the number : "))
sum = 0
while n > 0:
    digit = n % 10
    if(digit % 2 == 0):
        sum += digit
    n = n // 10
print(f"sum of even number is {sum}")
