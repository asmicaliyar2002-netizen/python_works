# remove digits  input = abc123xyz45
text = "abc123xyz45"
for i in text:
    if i.isalpha():
        print(i,end="")