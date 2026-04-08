import random
rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
game=[rock,paper,scissors]
rand=random.randint(0,2)
choice =int(input("what do you choose ? Type 0 for Rock ,1 for Paper or 2 for scissors.\n"))
print(game[choice])
print("computer choice :")
print(game[rand])
if choice ==0 and rand ==0 or choice ==1 and rand ==1 or choice ==2 and rand ==2:
      print("its a tie ;)")
elif choice==0 and rand==2 or choice==2 and rand==1 or choice==1 and rand==0 :
      print("you won!!!!:)")  
else:
      print("you lost:(")   