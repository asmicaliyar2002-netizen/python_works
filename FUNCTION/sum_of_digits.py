# define a function to return the sum of digits of the number entered

# def sum_digit(num):
#     sum = 0
#     while(num > 0):
#         digit = num % 10
#         sum += digit
#         num //= 10
#     print(sum)
# sum_digit(123)

def sum1(n):
    sum =0
    for i in str(n):
        sum+= int(i)
    print(sum)
sum1(123)