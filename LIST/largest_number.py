# wap to get the largest number from the list given without using shortcuts 

numbers = [5,7,2,3,4,5,8,9,1]
largest = numbers[0]
for i in numbers:
    if i > largest:
        largest = i
print(largest)
# numbers.sort()
# print(numbers[-1])