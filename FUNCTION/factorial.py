# define a function to return the factorial
 # 5 >>> 1*2*3*4*5

# def factorial(num1):
#     fact =1
#     for i in range(1,num1+1):
#         fact *= i
#     print(fact)

# factorial(5)


# loop
# for i in range(10):
#     n = int(input("enter the number :"))
#     factorial(n)

# -------------------------------------------

# using return

def factorial(n):
    fact = 1
    for i in range(1,n+1):
        fact *= i
    return fact
print(factorial(5))