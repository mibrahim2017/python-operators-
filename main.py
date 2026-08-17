print("smart school planner")
print("answer three questions and i will help plan your day\n")

day=input("what day is it(monday to sunday) :").lower()
weather=input("what is the weather today(sunny/rainy/cloudy) :").lower()
homework=input("is your homework done?(yes or no) :").lower()

print()
print(f"your plan for {day} is")
print("-"*35)

if day=="sunday" or day=="saturday":
    print("day type: weekend,enjoy your freetime!!")
elif day=="monday":
    print("day type: first day of the week,pack your weekly planner")
elif day=="friday":
    print("day type: last school day of the week,return your library books")
elif day in ("tuesday","wednesday","thursday"):
    print("day type: regular school day,stay focused")
else:
    print("invalid day")

if weather=="sunny" and homework=="yes":
    print("after school, head to the park, weather is nice and homework is done")
if weather=="cloudy" or weather=="rainy":
    print("weather tip, pack your umbrella, it may get wet outside")