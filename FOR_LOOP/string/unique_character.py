# wap to get a unique characters from a string joined together
# output = poain


text = "programming"
new = ""
for i in text:
    if text.count(i) == 1:
        new += i
print(new)
