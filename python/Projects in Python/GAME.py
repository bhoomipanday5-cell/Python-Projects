#GAME(GUESS THE NUMBER GAME)
import time
a=int(input("enter your number"))
time.sleep(1)
while(a>=0):
    print("lets se what your result")
    time.sleep(1)
    if (a%5==0):
        print("wah!you got 100 points")
        break
    else:
        print("wrong , try again")
        break
    a+=1



            

    