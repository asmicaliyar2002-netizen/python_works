#   count the even digit in a numer


n = int(input("Enter the number :"))
count = 0
for i in str(n):
    if int(i) % 2 == 0:
        count += 1
print(count)