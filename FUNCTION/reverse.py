# define a function to reverse a number enter by user

def reverse_number(num1):
    temp = num1
    reverse = 0
    while(num1> 0):
        digit = num1 % 10
        reverse = reverse *10 + digit
        num1 //= 10
    # if reverse == temp:
    #     print("palindrome")
    # else:
    #     print("not palindrome")
    print(reverse)

reverse_number(123)