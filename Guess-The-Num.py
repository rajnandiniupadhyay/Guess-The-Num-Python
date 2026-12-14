# Guess the Number
import random

target=random.randint(1,100)

while True:
    choice=input("Enter your guess or Quit(Q):")
    if(choice =="Q"):
        break
    
    choice=int(choice)
    if(choice==target):
        print("Correct guess!!!")
        break
    elif(choice<target):
        print("Your number is too small, Take a bigger guess" )
    else:
        print("your number is too big, take a smaller guess")


print("---Game Over---")
print("Your random number was", target)



