# count the occurance of a given character

text = "programming"
new = "g"
count = 0
for i in text:
    if i in new:
        count += 1
print(count)