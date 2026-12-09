# wap to remove all the prime nos(should be greater than 1) from the list

numbers = [3,1,5,8,6,14,13,11]
for num in numbers.copy():
    if num > 1:
        for i in range(2,num):
            if num % i == 0:
                break
        else:
            numbers.remove(num)
print(numbers)
