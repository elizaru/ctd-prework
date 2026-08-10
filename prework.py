# This program checks if the user has enough time to study.

name = input("What is your name? ")
free_hours = float(input("How many free hours do you have today? "))

study_goal = 2

print(name + " has " + str(free_hours) + " free hours today.")

if free_hours >= study_goal:
    print("You have enough time to study.")
else:
    print("You should do a shorter study session.")
