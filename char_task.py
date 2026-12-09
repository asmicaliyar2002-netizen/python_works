char_1 = ["a","b","c"]
char_2 = ["p","q","r","s"]

# o/p = "apbqcrs"

new = ""
for i in range(len(char_1)):
    new += char_1[i]
    new += char_2[i]
for j in char_2[len(char_1):]:
    new =new + j
print(new)
    



    
