# define a function to get the total number of vowels in the string enter by user

def number_of_vowels(text):
    count=0
    for i in text.lower():
        if i in "aeiou":
            count +=1
        print(count)
number_of_vowels("programming")