#countdown timer
import time
name=input("enter your good  name")
countdown=int(input("enter your countdown"))
for count in range(1,countdown+1):
   
    print(count)
    time.sleep(1)
    
print(f"happy birthday {name}")
    

