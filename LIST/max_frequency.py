# find the element with max frequency

numbers = [2,4,2,5,6,2,4]

#op - element = 2
#     frequency = 3

max_elements = 0
max_count = 0
for i in numbers:
    count = numbers.count(i)
    if count > max_count:
        max_count = count
        max_elements = i
print("Element =",max_elements)
print("Frequency =",max_count )