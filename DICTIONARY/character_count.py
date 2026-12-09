# wap to print the character along with their count in a string given

text = "programming"
elements = {} # defining a dictionary
for i in text:
    elements[i] = text.count(i)
print(elements)