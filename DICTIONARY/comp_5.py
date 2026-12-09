# given a sentence ,use list comprehension to build a list of words that have more than 4 letters


text = "python is a programming language"

# o/p= ["python","programming","language"]
#print([i for i in text.split() if len(i) > 4])
#-----------------------------------------------
words= [ "python","programming","language"]
# new = {}
# for i in text:
#     new[i] = len(i)
# print(new)

print({i:len(i) for i in words})
#--------------------------------------------
name = "programming"
print({i:name.count(i) for i in name})