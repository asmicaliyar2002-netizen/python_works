# wap to get the output >>
# text = " ProGraMMinGLanGUAge">>get only small letters as a string

text = "ProGraMMinGLanGUAge"
new = ""
for i in text:
    if i.islower():
        new += i
print(new)