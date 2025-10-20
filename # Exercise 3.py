# Exercise 3
information = {}

information["name"] = str(input("type your name: " ))
information["hometown"] = str(input("type your hometown: " ))

while True: 
    information["age"] = input("type your age: " )
    if information["age"].isdigit():
        break
    print("Invalid, try again!")

print(f"\nstudent name: {information['name']} \nstudent hometown: {information['hometown']} \nstudent age: {information['age']}")
