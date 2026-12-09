# check whether a number is palindrome or not 
n = 121
num = n
rev = 0
while n > 0:
    digit = n % 10
    rev = rev * 10 + digit
    n = n // 10
if rev == num:
    print("palindrome")
else:
    print("not palindrome")