# find the longest word in a sentence

text = "python is a powerful programming langugage"
words = text.split()
long_word = ""
for i in words:
    if len(i) > len(long_word):
        long_word = i
print("longest word is :",long_word)