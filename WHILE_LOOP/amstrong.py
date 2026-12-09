number = int(input("Enter the number :"))
temp = number
sum = 0
length = len(str(number))
while number > 0:
    digit = number % 10
    sum += digit ** length
    number //= 10
print("Amstrong" if temp == sum else "Not Amstrong")