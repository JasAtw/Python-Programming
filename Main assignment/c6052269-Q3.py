from random import randint

# Generate random integer between 1 and 100
integer = randint(1, 100)
num_guesses = 5

# Allow only 5 guesses
for i in range(0,num_guesses):
    a = int(input("Guess a number between 1 and 100:"))
    
    # Check guess and provide with feedback
    if a == integer:
        print("You win!")
        break
    elif a > integer:
        print("Too high")
    else:
        print("Too low")

# If all five guesses are wrong then show a losing message    
if a != integer:
    print("You lose!")
        
    

    
