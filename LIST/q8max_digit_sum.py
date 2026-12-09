# find number with maximum digit sum

numbers =[ 123,999,456,87]
max_sum = 0
max_number = 0
for num in numbers:
    temp = num
    digit_sum = 0
    while temp > 0:
        digit = temp % 10
        digit_sum += digit
        temp = temp // 10
    print("digit sum of ",num,"=",digit_sum)
    if digit_sum > max_sum:
        max_sum = digit_sum
        max_number = num
print("\n numbers with max digit =",max_number)
print("max digit sum =",max_sum)