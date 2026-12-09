# write a program that takes a list of integers and perform the following steps:
# numbers = [3,2,4,5,6,7,8] >>>>> [7,8,3,2,4,5,6]
# *) rotate the list to the right by 2 position(last 2 elements move tto front)
# *)replace every even numbers wit its half and odd with double
# *)finally print modified list

numbers = [3,2,4,5,6,7,8]
for i in range(2):
    n = numbers.pop()
    numbers.insert(0,n)
print(numbers)
new =[]
for num in numbers:
    if(num % 2 == 0):
        num //= 2
        new.append(num)
    else:
        num **= 2
        new.append(num)
print(new)