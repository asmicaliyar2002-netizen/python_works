def remove_vowels(text):
    vowels = "aeiou"
    new = ""
    for i in text:
        if i not in vowels:
            new += i
    print(new)
        
remove_vowels("education")        