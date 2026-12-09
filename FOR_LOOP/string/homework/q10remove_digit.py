# remove all digit from a string

text = "Py123thon45"
new = ""
for i in text:
    if i.isalpha():
        new += i
print(new)