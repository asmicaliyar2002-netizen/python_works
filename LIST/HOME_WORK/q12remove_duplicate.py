# remove duplicate characters while maintaining order

text = "programming"
new = ""
for i in text:
    if i not in new:
        new += i
print(new,end="")