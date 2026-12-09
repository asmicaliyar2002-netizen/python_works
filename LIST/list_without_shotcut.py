# wap to get the number from the list given withot using any shortcut

numbers = [5,7,2,3,4,5,8,9,1]
largest = numbers[0]
for i in numbers:
    if i > largest:
        largest = i
print(largest)