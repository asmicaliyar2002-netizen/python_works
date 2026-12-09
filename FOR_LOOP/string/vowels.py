# wap to print the vowels in the string enter  by user
 

text = input("Enter the string :")
vowels = "AEIOUaeiou"
count = 0
new = ""
for i in text:
    if i in vowels:
        count += 1
        print(i,count)
        new += i
        print(new)
