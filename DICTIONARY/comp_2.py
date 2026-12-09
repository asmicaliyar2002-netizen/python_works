# from a list of strings,
# build a list of strings that start with the letter 'a'

words = ["arun","apple","python","ml","arab"]

# o/p ["arun","apple","arab"]
print([i for i in words if i[0] == "a"])
