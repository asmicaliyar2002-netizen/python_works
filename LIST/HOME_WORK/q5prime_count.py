# count how many prime numbers are present between 1 and N

n = 10
count = 0
for i in range(1,n + 1):
    if i > 1:
        
        for j in range(2,i):
            if i % j == 0:
            #rint("not prime")
                break
        else:
            count += 1
print(count)