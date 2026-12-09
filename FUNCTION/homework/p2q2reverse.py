# reverse string using while
# input = Programming

text = "Programming"
reverse =""
i = len(text)-1
while i>=0:
    reverse += text[i]
    i -=1
print(f" reverse :{reverse}")

