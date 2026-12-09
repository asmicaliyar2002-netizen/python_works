# compress a string 
# example = aaabbc - a3b2c1


text = "aaabbccc"
new = ""
count = 0
for i in text: #a  
        if i not in new:
            
                new += i + str(text.count(i))
print(new)
