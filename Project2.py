import random
while True:
    ui = input("Enter ur choice: (rock/paper/scissors)")
    aa = ["rock","paper","scissors"]
    ca = random.choice(aa)
    if ui == ca:
        print("Tie!")
    elif ui == "rock":
        if ca == "scissors":
            print(" rock user wins!")
        else:
            print(" paper computer wins!")
    elif ui == "paper":
        if ca == "rock":
            print(" paper user wins!")
        else:
            print(" scissors computer wins!")
    else:
        if ca == "paper":
            print(" scissors user wins!")
        else:
            print(" rock computer wins")
    pa = input("play again? (y/n)")
    if pa != "y":
        break