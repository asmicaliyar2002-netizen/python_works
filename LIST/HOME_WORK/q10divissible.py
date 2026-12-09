# count how many digits are divisible by 3


n = 1234567893
count = 0
for i in str(n):
    if int(i) % 3 == 0:
        count +=1
print("digits divisible by 3 is ",count)