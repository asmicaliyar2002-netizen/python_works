# replace every vowels with '*'

words = ['python','education','apple']
vowels = "aeiouAEIOU"
for word in words:
    new_word = ""
    for i in word:
        if i in vowels:
            new_word += "*"
        else:
            new_word += i
    print(new_word)