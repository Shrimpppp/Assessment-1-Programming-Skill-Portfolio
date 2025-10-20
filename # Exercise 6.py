# Exercise 6
count = 5
password = ""

while count >= 1:
    password = int(input("Enter a password: "))
    if password == 12345:
        print("Correct password")
        break
    else:
        print("Incorrect, Try again")
        count = count - 1
        print(f"{count} Attempts remaining")
