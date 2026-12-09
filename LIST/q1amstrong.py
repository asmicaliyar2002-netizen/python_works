# find the amstrong number in a list
numbers = [153,123,370,456,407,500]
print("amstrong numbers are :")
new = []
for num in numbers:
    temp = num
    d = len(str(num))
    total = 0
    while temp > 0:
        digit = temp % 10
        total = total +(digit ** d)
        temp = temp // 10
    if total == num:
        new.append(num)
print(new) 