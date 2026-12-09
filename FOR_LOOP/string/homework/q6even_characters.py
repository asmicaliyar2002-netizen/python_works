# print characters  at even indices 

text = "python"
new = ""
for i in text:
    if text.index(i) % 2 == 0:
        new += i
print(new)