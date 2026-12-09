# get the character having largest frequency from the string

text ="programmming"
largest = 0
element = ""
for i in text:
    if text.count(i) > largest:
        largest = text.count(i)
        element = i

print(element,largest)