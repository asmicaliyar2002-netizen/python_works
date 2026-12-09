# count different types of elements 
data = ['A','5','@','b','9','#','z']
alphabets = 0
digits = 0
special = 0

for i in data:
    if type(i) == str:
        if i.isalpha():
            alphabets += 1
        elif i.isdigit():
            digits += 1
        else:
            special += 1
print("Alphabets = ",alphabets)
print("Digits = ",digits)
print("Special characters = ",special)