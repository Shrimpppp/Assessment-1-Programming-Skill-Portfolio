#Exercise 5
months = {
         1: 31,
         2: 28,
         3: 31,
         4: 30,
         5: 31,
         6: 30,
         7: 31,
         8: 30,
         9: 31,
         10: 30,
         11: 31,
         12: 30,
}
leap = input("is it a leap year (y/n)?: ")
if leap.lower() == "y":
    leap = True
else:
    leap = False
    
if leap:
    months[2] = 29
else:
    months[2] =28
    print("not a leap year")
question = int(input("which month number? "))
print(f"month number {question} has {months[question]} days")
