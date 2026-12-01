
import random

'''
1 for Snake
-1 for Water
0 for Gun
'''

computer = random.choice([1, -1, 0])

youstr = input("Enter your choice (w, s, g): ").lower()

youdict = {"s": 1, "w": -1, "g": 0}

if youstr not in youdict:
    print("Invalid choice! Please enter w, s, or g.")

else:
    you = youdict[youstr]

    reversedict = {1: "Snake", -1: "Water", 0: "Gun"}

    print(f"\nYou chose: {reversedict[you]}")
    print(f"Computer chose: {reversedict[computer]}")

    if computer == you:
        print("It's a Draw!")

    elif (computer - you) in [-1, 2]:
        print("You Lose!")

    else:
        print("You Win!")
