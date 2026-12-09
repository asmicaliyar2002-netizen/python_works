number = int(input("Enter the number :"))
temp = number
reversed = 0
while(number > 0):
    digit = number % 10
    reversed = reversed * 10 + digit
    number //= 10
print(f"Palindrome" if temp == reversed else "Not palindrome")
print(reversed)