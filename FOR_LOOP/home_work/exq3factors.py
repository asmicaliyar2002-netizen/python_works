# print all factors of a given numbers 

n = int(input("Enter the number :"))
fact = 1
for i in range(1,n+1):
    if(n % i == 0):
        fact += i
        print(fact)