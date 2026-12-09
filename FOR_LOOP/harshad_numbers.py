number = int(input("Enter the number :"))
sum = 0
for i in str(number):#converts the number to string so we can took each digit
    sum += int(i) # convert i into integer for adding whether it is in string
print(f"Harshad" if number % sum == 0 else "Not harshad")

# n = 18
# temp = n
# sum = 0
# while (n>0):
#     d = n % 10
#     sum += d
#     n //= 10
# print("harshad" if temp % sum == 0 else "not harsha")