import random
stone='✊'
papper='📃'
scissor='✂️'
game_image=[stone,papper,scissor]
user=int(input("Enter your Choice Stone(0),Papper(1),Scissor(2):"))
if user>=3 or user<0:
    print("Invalid Number, and You Loss")

else:
    comp=random.randint(0,2)
    print(game_image[user])
    print("computer choice:",comp)
    print(game_image[comp])
    if user==comp:
        print("It is Draw")
    elif user==0 and comp==2:
        print("You Win.")
    elif user==2 and comp==0:
        print("You Loss")
    elif user<comp:
        print("You Loss")
    elif comp<user:
        print("You Win")
    

