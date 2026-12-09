# print all prime numbers
n = 20
print("prime numbers are:")
for i in range(2,n+1):# i=2
    is_prime = True
    for j in range(2,i):
        if i % j == 0:
            is_prime = False
            break
    if is_prime:
        #print("prime numbers are:")
        print(i,end=" ")
