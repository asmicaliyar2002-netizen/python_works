# wap to remove even numbers from the given list
# words = ["python","machine","hello","dl"]

numbers = [2,3,4,6,9,11,10]

for i in numbers.copy():
    if i % 2 == 0:
        numbers.remove(i)
print(numbers)