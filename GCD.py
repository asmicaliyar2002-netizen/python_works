# greatest common divisor
#=========================
# GCD (20,28) = 4: factors of 20 are 1,2,4,5,10,20
# factors of 28 are 1,2,4,7,14,28
# the largest shared factor is 4
num1 = 20
num2 = 28
for i in range(1,min(num1,num2)+1):
    if num1 % i == 0 and num2 % i == 0:
        gcd = i
print(gcd)