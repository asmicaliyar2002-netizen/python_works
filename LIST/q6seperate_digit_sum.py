# separate even and odd digit sum

numbers = [1234,5678,2468]
for num in numbers:
    even_sum = 0
    odd_sum = 0
    temp = num
    while temp > 0:
        digit = temp % 10
        if digit % 2 == 0:
            even_sum += digit
        else:
            odd_sum += digit
        temp = temp // 10
print("numbers = ",num)
print("even digit sum =",even_sum)
print("odd digit sum =",odd_sum)
print()