# wap to get count of uppercase latters and lowercase from the string 
# twxt = "ProGraMMinGLanGUAge"

text = "ProGraMMinGLanGUAge"
upper_count = 0
lower_count = 0
for i in text:
    if i.isupper():
        upper_count += 1
    else:
        lower_count += 1
print(f"upper case count is {upper_count}",  f"lowercase count is {lower_count}")