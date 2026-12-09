 # count numbers of uppercase and lowercase letters in string

text = "PyTHon123"
upper_count = 0
lower_count = 0
for i in text:
    if i.isupper():
        upper_count += 1
    elif i.islower():
        lower_count += 1

print(f"upper number count is {upper_count} , lower number count is {lower_count}")