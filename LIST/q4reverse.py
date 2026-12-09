# reverse only the strings

data = ['python', 10,'django',20,'AI']
result = []
for item in data:
    if type(item) == str:
        result.append(item[::-1])
    else:
        result.append(item)
print("Result :",result)