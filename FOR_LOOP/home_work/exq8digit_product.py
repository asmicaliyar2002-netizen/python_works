#  find the product of the digits of a number 


n = int(input("Enter the number :"))
product = 1
for i in str(n):
    product *= int(i)
print(product)