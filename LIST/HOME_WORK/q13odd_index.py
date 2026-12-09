# print characters at odd index position

text = input("Enter the text : ")
for i in range(len(text)):
    if i % 2 != 0:
        print(text[i],end="")