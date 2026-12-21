import random
playing = True
number = random.randint(0,9)

print("I will guess a number from 0 to 9")
print("You win if u guess it correct")
while playing:
    guess = int(input("Enter your guess: "))
    if number == guess:
        print("You win!")
        print("The number is", number)
        break
    else:
        print("Not quite right, Try again!")