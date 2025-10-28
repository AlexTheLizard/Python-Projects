import random

Number = random.randint(1,10)
Number_Guess = int(input("Pick a number 1 through 10: "))

while Number_Guess != Number:
    if Number_Guess < Number:
        print("More than that")
        Number_Guess = int(input("Pick a number 1 through 10: "))
    elif Number_Guess > Number:
        print("Less than that")
        Number_Guess = int(input("Pick a number 1 through 10: "))

print("Correct!")
