# set a variable called totel to 0 .ask the use to enter 5 numbers
#  and after each input ask them if they want that number included.
# if they do,then add the number to the total.if they do not want 
# it included,dont't add it to the total.after they have entered 
# all five numbers,displaytotal


total = 0
for i in range(1,6):
    n = int(input("Enter the number :"))
    choice =input("u want to add number ?")
    if choice == "yes":
        total += n
    else:
        print("not include")
print(total)