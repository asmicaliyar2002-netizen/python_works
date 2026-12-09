# count vowels and consonants in a string
 
text = input("Enter the string = ")
vowels = "AEIOUaeiou"
vowel_count = 0
consonant_count = 0
for i in text:
    if i in vowels:
        vowel_count += 1
    else:
        consonant_count += 1
print("vowel count from the string = ",vowel_count)
print("consonant count from the string = ",consonant_count)
