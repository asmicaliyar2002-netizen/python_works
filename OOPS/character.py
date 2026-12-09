# create a class Character and methods
# method1 accept a string and return each character with its count
# method2 accepts the string and return the string with unique characters(remove duplicates)

class Character():
    def method_1(self,word): # programming
        return {i:word.count(i) for i in word}
    def unique(self,word):
        return set(word)

obj1 = Character()
print(obj1.method_1("programming"))