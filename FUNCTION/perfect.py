# define a functionto check a number is perfect or not using return statement
# 6 >>> 1,2,3   "perfect"

def perfect(n):
    sum = 0
    for i in range(1,n):
        if n % i == 0:
            sum += i

    return "perfect" if sum == n else "not perfect"
print(perfect(6))