# second smallest

numbers = [20,13,10,30,7,11]
smallest = float("inf") # infinity
sec_smallest = float("inf")
for i in numbers:
    if i < smallest:
        sec_smallest = smallest
        smallest = i
    elif i > smallest and i < sec_smallest:
        sec_smallest = i
print(sec_smallest) 