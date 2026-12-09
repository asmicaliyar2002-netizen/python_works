# proper divisors sum is equal to the number that we entered

n = 100
sum = 0
for i in range(1,n): # (i,n // 2 +1)
    print(i)
    if n % i == 0:
        sum += i
print(f"perfect" if sum == n else "not perfect")