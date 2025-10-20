# Exercise 4
capital = {
         "france": "paris"
}
print("What is the capital of france?")
answer = str(input("enter your guess: "))
while True:
    if answer.lower() == "paris":
        print(f"Correct! It is {answer}." )
        break
    else:
        answer = str(input("Incorrect, Try again! enter your guess: "))

cc = {"France": "Paris",
           "UK": "London"}
for country in cc:
    guess = input(f"what is the capital of {country}?: ")
    print(country)
    if guess.lower() == cc[country].lower():
        print("you got it correct")
    else:
        print(f"incorrect answer, the answer is {cc[country]}")
