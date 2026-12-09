n = int(input("Enter the number : "))
i = 1
count = 0
while(i <= n):
    if i % 3 == 0 or i % 5 == 0:
        count +=1
    i +=1
print(count)