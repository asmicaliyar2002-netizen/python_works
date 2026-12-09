# wap to get the division of two numbers

num1 = int(input("Enter the 1st number :"))
num2 = int(input("Enter the 2nd number :"))

try: # used to keep the risky code(where the exception may occure during runtime)
    result = num1 / num2
    print(result)
except: # runs only if any exception occurs in try block
    print("division by zero is not possible")

print("End...")