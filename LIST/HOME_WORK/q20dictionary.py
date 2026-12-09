students = {"Rahul":82,
            "Anu":91,
            "Arjun":78,
            "Meera":95}
highest = 0
topper = ""
for name in students:
    if students[name] > highest:
        highest = students[name]
        topper = name
print("topper :",topper)