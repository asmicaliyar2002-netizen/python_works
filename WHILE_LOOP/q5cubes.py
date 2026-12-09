# find the sum  of cubes from 1 to n

n = int(input("Enter the number : "))
i = 1
cube = 0
sum = 0
while(i <= n):
    cube = i ** 3
    sum += cube
    i += 1
print(sum)
