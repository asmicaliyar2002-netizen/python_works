# most frequent character from each itms "p","a"

items = ["apple","banana","grape"]
frequent_chars = []
for word in items:
    largest = 0
    for i in word:
        if word.count(i) > largest:
            largest = word.count(i)
            char = i
    if largest > 1:
        frequent_chars.append(char)
print(frequent_chars)