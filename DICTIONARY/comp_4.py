# create a new list containing only the square of numbers that are divissible by 3 from 1 to 20

print([i **2  for i in range(1,21) if i % 3 == 0])