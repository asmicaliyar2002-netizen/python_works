# print numbers divisible by both 3 and 5

#int(input("Enter the number : "))
for i in range(1,51):
    if i % 3 == 0 and i % 5 == 0:
        print(i)