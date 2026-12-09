# define a function palindrome from the list of words

words = ["madam","python","level","code","radar"]

#o/p :["madam","level","radar"]

result = lambda words:[i for i in words if i==i[::-1]]
#result = lambda words:[i[::-1] for i in words]
print(result(words))