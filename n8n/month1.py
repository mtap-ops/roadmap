

import random
def play():
    no=random.randint(1,100)
    print("computer selected a no now u have to guess it" )

    while True:
        guess=int(input("guess number"))

        try:
            if guess > no:
                print("Too high") 
            elif guess < no:
                print("Too low")   
            else:
                print("u guessed it right")
                break
        except ValueError:
            print("please enter a valid no.")

play()                        