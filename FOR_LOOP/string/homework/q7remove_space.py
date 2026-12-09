# remove all space from the string

text = "Python is easy"
new =""
for i in text:
    if i != " ":
        new += i
print(new)