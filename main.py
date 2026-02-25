import random

computer = random.choice([1, -1, 0])   # computer picks randomly
amit = input("Enter your choice (s for snake, w for water, g for gun): ")

myDict = {"s": 1, "w": -1, "g": 0}
reverseDict = {1: "snake", -1: "water", 0: "gun"}

user = myDict[amit]

print(f"You chose {reverseDict[user]}")
print(f"Computer chose {reverseDict[computer]}")

if computer == user:
    print("Draw")
else:
    if computer == -1 and user == 1:
        print("You win!")
    elif computer == -1 and user == 0:
        print("You lose!")
    elif computer == 1 and user == -1:
        print("You lose!")
    elif computer == 1 and user == 0:
        print("You win!")
    elif computer == 0 and user == -1:
        print("You win!")
    elif computer == 0 and user == 1:
        print("You lose!")
    else:
        print("Something went wrong")