# check palindrome input : madam 

text = "madam"
for i in text:
    if text[::-1]==text:
        print("palindrome")
    else:
        print("not palindrome")