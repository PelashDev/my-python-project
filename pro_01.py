import random
import sys
import enum as Enum 


def play_rps():

        class RPS(Enum):
            ROCK = 1
            PAPER = 2
            SCISSORS = 3


        playerchoice = input("Enter... \n1 for rock, \n2 for paper, \n3 for scissors:\n\n")


        if playerchoice not in ["1","2","3"]:
            
            print("You must enter 1, 2, 3.")
            return play_rps()
        
        player = int(playerchoice)

        computerchoice = random.choice("123")

        computer = int(computerchoice)

                        
        print("\n You chose " + str(RPS(player)).replace('RPS',".").title() + ".")
        print("python chose " + str(RPS(computer)).replace('RPS',".").title() + ".\n")
                        

        if player == 1 and computer == 3:
                            print("You win!")
        elif player == 2 and computer == 1:
                            print("You win!")
        elif player == 3 and computer == 2:
                            print("You win!")
        elif player == computer:
                            print("Tie")
        else:
         print("python wins!")

        print("\nPlay again?")

        while True:
            playagain = input(" \nY for yes or \nQ to Quit\n\n")
            if playagain.lower() not in ["y", "q"]:
                continue
            else:
                break
                                
            if playagain.lower() == "y":
                return play_rps()
            else:
                print("\n🥳🥳🥳")
                print("Thank you for playing!\n")
                                
                sys.exit("Bye! 👋")
        
play_rps()
                            
                    
                            
                            