import random

''' 1 for snake 
    -1 for water 
     0 for gun '''

computer = random.choice([1,-1,0])

youstr = input("entre your choice from w , s and g ")
youdict = {"s":1 , "w":-1, "g":0}
you = youdict[youstr]
reversedict = {1:"Snake",-1:"Water",0:"Gun"}

print(f"you choose {reversedict[you]} \n computer choose {reversedict[computer]}")


if(computer == you):
    print("it is a draw !")
    
    
else:

  if(computer == 1 and you == -1):
     print("you lose !")

  elif(computer == 1 and you == 0):
     print("you win !")

  elif(computer == -1 and you == 1):
     print("you win!")

  elif(computer == -1 and you == 0):
     print("you lose!")

  elif(computer == 0 and you == -1):
     print("you win!")

  elif(computer == 0 and you == 1):
     print("you lose!")

  else:
     print("something went wrong !")
     
