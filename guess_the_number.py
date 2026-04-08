
print("""  _____                          _    _                                      _                                                  
|  __ \                        | |  | |                                    | |                                                 
| |  \/ _   _   ___  ___  ___  | |_ | |__    ___   _ __   _   _  _ __ ___  | |__    ___  _ __    __ _   __ _  _ __ ___    ___  
| | __ | | | | / _ \/ __|/ __| | __|| '_ \  / _ \ | '_ \ | | | || '_ ` _ \ | '_ \  / _ \| '__|  / _` | / _` || '_ ` _ \  / _ \ 
| |_\ \| |_| ||  __/\__ \\__ \ | |_ | | | ||  __/ | | | || |_| || | | | | || |_) ||  __/| |    | (_| || (_| || | | | | ||  __/ 
 \____/ \__,_| \___||___/|___/  \__||_| |_| \___| |_| |_| \__,_||_| |_| |_||_.__/  \___||_|     \__, | \__,_||_| |_| |_| \___| 
                                                                                                 __/ |                         
                                                                                                |___/                          
                                                 
  """)
print("Welcome to guess the number game ,you will be asked to pick a number between 1 and 100")
level=input("Type 'easy' for simpler game or Type 'hard' for a harder one : ")
import random

guess=10
won=0
if  level=="hard":
    guess=5

number= random.randint(1,100)
print(number)
while guess >0:
    tries=guess-1
    g=int(input("guess a number :"))
    if g<number:
        print("The number you chose is smaller than the number chosen!")
        print(f"You have {tries} guesses left!")
        guess=guess-1
    elif g>number:
        print("The number you chose is higher  than the number chosen!")
        print(f"You have {tries} guesses left!")
        guess=guess-1
    else:
        print("correct answer you won!!")
        won=1
        break
if won!=1 and guess==0:
    print("you lost ! GAME OVER !!")



