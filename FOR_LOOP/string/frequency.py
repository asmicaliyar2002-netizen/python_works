# wap  to get the frequency of the string 
# p , 1
# r ,2

text = "programming"
new = ""
for i in text:
    if i not in new:
        print(i,text.count(i))
        new += i
        