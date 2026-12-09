num = int(input("Enter the number :"))
if num == 0:
    print("count is 1")
else:
    count = 0
    while(num != 0):
    #digit = num % 10
    #count += 1
        num //= 10
        count += 1
    print(f"total digits in the number is {count}")
