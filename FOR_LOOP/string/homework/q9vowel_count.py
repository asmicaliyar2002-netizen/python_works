# count how many  times each vowels appears

text = "Education"
vowels = "AEIOUaeiou"
count = 0
for i in text:
    if i in vowels:
        count += 1
print(count)