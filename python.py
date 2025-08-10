# timings 
# 0 - 12 - Morning
# 12 - 16 - Afternoon
# 16 - 20 - Evening
# 20 - 24 - Night

def greet_user(name, time):
    if time < 0 or time > 24:
        print("Invalid time")
    elif time < 12:
        print("Good Morning", name)
    elif time < 16:
        print("Good Afternoon", name)
    elif time < 20:
        print("Good Evening", name)
    elif time < 24:
        print("Good Night", name)
    else:
        print("Invalid time")

greet_user("Raju", 16)

# the output should be - Hello Raju, Good Afternoon
