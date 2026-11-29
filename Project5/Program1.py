
#Taken from week 2 and changed to use a dictionary instead of if else statement

Hurricane_Sp=float(input("What is the current speed of the hurricane? (enter in mph)"))

hurricane_speed= {

    range(74,96):"You are experiencing a level 1 hurricane.",
    range(96,110):"You are experiencing a level 2 hurricane.",
    range(111,129):"You are experiencing a level 3 hurricane.",
    range(130,157):"You are experiencing a level 4 hurricane.",
    range(158,1000):"You are experiencing a level 5 hurricane",
}

# if Hurricane_Sp >=157:
#     print("You are experiencing a level 5 hurricane! DANGER PLEASE SEEK HELP!")
# elif Hurricane_Sp in range(130,157):
#     print("You are experiencing a level 4 hurricane! Please Evacuate!")
# elif Hurricane_Sp in range(111,129):
#     print("You are experiencing a level 3 hurricane!")
# elif Hurricane_Sp in range(96,110):
#     print("You are experiencing a level 2 hurricane.")
# elif Hurricane_Sp in range(74,96):
#     print("You are experiencing a level 1 hurricane.")
# else:
#     print("You are not experiencing a hurricane, please try again later.")

def get_level(mph):
    for mph_range, level in hurricane_speed.items():
        if mph in mph_range:
            return level

print (get_level(Hurricane_Sp))