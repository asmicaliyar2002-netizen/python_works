# find the largest digit in a number 


n = int(input("Enter the number :"))

largest = 0
for i in str(n):
    if int(i) > largest:
        largest = int(i) 
print(f"largest number from the digit :{largest}")