# print every second character from string
# text = "python"
# output = yhn


text = "pythontp"
new = ""
for i in range(len(text)):
        if i % 2 != 0:
            new += text[i]
print(new)