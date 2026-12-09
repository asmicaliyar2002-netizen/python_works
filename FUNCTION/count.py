# count uppercase,lowercase,digit and special characters 
# text = "ProgramMING@123"


def character_count(text):
    upper_count = 0
    lower_count = 0
    digit_count = 0
    special_count =0
    for i in str(text):
        if i.isupper():
            upper_count +=1
        elif i.islower():
            lower_count += 1
        elif i.isdigit():
            digit_count += 1
        else:
            special_count += 1
    print(f"upper count :{upper_count} \n lower count: {lower_count} \n digit count :{digit_count} \n special character :{special_count}")
character_count("ProgramMING@123")