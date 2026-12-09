# an automorphic number is a number 
# whose square ends in the same digit as the number itself
# 5 ---- 5^2 = 25
n = int(input("Enter the number :"))
length = len(str(n))
square = n ** 2
if square % 10 ** length == n:
    print("Automorphic")
else:
    print("Not automorphic")