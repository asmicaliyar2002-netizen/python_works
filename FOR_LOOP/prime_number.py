# n = int(input("Enter the number :"))
# for i in range(2,n):
#     if n % i == 0:
#         print(f"{n} not a prime number")
#         break
# else:
#     print(f"{n} is a prime number")


# n = int(input("Enter the number :"))
# while(n <= 1):
#     n = int(input("Enter the number greater then 1 :"))
# for i in range(2,n):
#     if n % i == 0:
#         print(f"{n} not a prime number ")
#         break
# else:
#     print(f"{n} is a prime number")



# find first 10 prime numbers from 100 to 1000

n = int(input("Enter the number : "))
count = 0
for i in range(100,1001):
    for j in range(2,n):
        if n % j == 0:
            break

    else:
        print(n)
        count +=1
        if count == 10:
            break