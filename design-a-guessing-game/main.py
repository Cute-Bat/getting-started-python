import random

try:
    random_number = random.randrange(100)

    correct_guess = False

    while not correct_guess:
        
        user_input = input("Guess a number between 0 and 100: ")
        number = int(user_input)
        if number == random_number:
            correct_guess = True
        elif number > random_number:
            print("Your number is too high!")
        elif number < random_number:
            print("Your number is too small!")

    print("You guessed the right number!")

except:
    print("Error! Not a number!")