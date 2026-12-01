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
#   in this code we observe pattern that if we subtract comp to you , we only lose in this these two condition 
# to short the code we can just write the 3-4 line of code 
  if((computer-you) == -1 or (computer-you) == 2 ):
     print("you lose !")
  
  else:
     print("you win !")