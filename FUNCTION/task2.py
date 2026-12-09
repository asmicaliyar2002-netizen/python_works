# string ="AABBCDAB"
# 1) find the first recursive character o/p = A
# 2) find all characters in the string that occur more than once and display their counts A=2 B=2
# 3) find the first character in the string that does not repeat

def is_recursive(text):
    
    #1) for i in text: # A
        #count = 0
    #     if text.count(i) > 1:
    #         print(i)
    #         break
    #---------------------------
    #2) new =""
    # for i in text:
    #     if text.count(i) > 1:
    #         if i not in new:
            
    #             print(i,text.count(i))
    #             new += i
    #--------------------------------
    #3)
    for i in text:
        if text.count(i)==1:
            print(i)
            break
is_recursive("AABBCDAB")