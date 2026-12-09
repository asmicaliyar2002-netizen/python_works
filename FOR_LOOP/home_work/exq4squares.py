# print the squares of numbers from 1 to n


n = int(input("Enter the numbers : "))
squares = 0
for i in range(1,n+1):
    squares = i ** 2
print(squares)