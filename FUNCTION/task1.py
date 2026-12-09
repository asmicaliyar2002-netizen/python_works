# define a function to reverse all characters in a given string that apper before the first 
# occurance of "P" 
#  the  "p" should not reversed
# if the character is not fount , the entire string should be reversed

def reversed(text):
    for i in text:
        if i == "p":
            print(text[0:text.index(i)][::-1]+text[text.index(i)::]) #"hello"
            break
    else:
        print(text[::-1])
reversed("hellopython")    