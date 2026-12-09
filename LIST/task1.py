# wap to get the numbers from 1 to n 

# n = int(input("Enter the number : "))
# numbers = []
# for i in range(1,n+1):
#     numbers.append(i)
# print(numbers)

#------------------------------------------

# [1,2,3,4,5]   o/p = [3,4,5,1,2]
numbers = [1,2,3,4,5]
for i in range(3):
    numbers.insert(0,numbers.pop())
print(numbers)
