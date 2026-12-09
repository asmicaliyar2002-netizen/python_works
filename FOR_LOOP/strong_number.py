number = int(input("Enter the number :"))
sum = 0
for num in str(number):
    fact = 1
    for i in range(1,int(num)+1):
        fact *= i
    sum += fact
print(f"Strong number" if number == sum else "Not strong number")