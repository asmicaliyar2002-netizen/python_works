# recursive working - call itself as a function 
# -----------------
# when we call the factoroial(5) it didnt get the immediate answer.it has to wind up a stack of finction
# cals until it hits the same Base

def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n-1)
    
print(factorial(5))
    
# return 5 * factorial(4) waiting
# return 4 * factorial(3) waiting
# return 3 * factorial(2) waiting
# return 2 * factorial(1) waiting
    