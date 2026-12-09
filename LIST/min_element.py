numbers = [5,7,2,3,4,5,8,9,1]
minimum = numbers[0]
for i in numbers:
    if i < minimum:
        minimum = i
print(minimum)