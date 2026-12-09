water_level = int(input("Enter the level in % : "))
if water_level == 0:
    print("Reservoir Empty")
elif water_level >= 1 and water_level <= 25:
    print("Critical Level")
elif water_level >= 26 and water_level <= 50:
    print("Low Level")
elif water_level >= 51 and water_level <= 75:
    print("Normal Level")
elif water_level >= 76 and water_level <= 100:
    print("Full Capacity")
else:
    print("Flood Alert...")