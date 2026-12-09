# print the difference between every pair of consecutive prime numbers from 1 to n


n = int(input("Enter the number :"))
difference = 0
for i in range(2,n+1):
    #i =1
    for j in range(2,i):
        if i % j == 0:
            break
    else:
        if difference > 0:
            print(i - difference)
        difference = i