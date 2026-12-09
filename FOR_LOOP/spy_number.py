number = int(input("Entr the number :"))
sum = 0
product = 1
for i in str(number):
    sum += int(i)
    product *= int(i)
print(f"Spy number "if sum == product else "Not spy")

# using while

# number = 123
# temp = 0 
# sum = 0
# product = 1
# while(number > 0):
#     digit = number % 10
#     sum += digit
#     product *= digit
#     number //= 10
# print(f"spy" if sum == product else "not spy")