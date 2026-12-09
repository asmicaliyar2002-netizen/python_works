# find the largest digit in a number
n = 294816
largest = 0
for i in str(n):
    if int(i) > largest:
        largest = int(i)
print("largest digit = ",largest)