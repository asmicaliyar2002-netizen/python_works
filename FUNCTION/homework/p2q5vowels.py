# count vowels / consonents input = education

text = "education"
vowels = "aeiou"
count = 0
countc = 0
for i in text:
    if i in vowels:
        count += 1
    else:
        countc += 1
print(f"vowels : {count} , consonents : {countc}")
