# print all numeric characters from a string

text = "Abc12Cd345"
new =""
for i in text:
    if i.isdigit():
        new += i
print(new)