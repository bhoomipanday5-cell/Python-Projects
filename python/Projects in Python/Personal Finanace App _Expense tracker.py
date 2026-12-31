#Personal Finanace App _Expense Tracker

import time
print("WELCOME IN THIS EXPENSE TRACKER")
time.sleep(2)
print("Here is your menu")
time.sleep(1)
print("a.expenses added")
print("b.show all expenses by me")
print("c.show my total spending")
print(" d.show my rest money")
totalspending=0
while True:


    userwant=input("enter your choice").strip()
    if (userwant=="a"):
        product=input("enter your product name")
        amount=float(input("enter the amount of product"))
        typeofproduct=input("enter the type of product")
        date=input("enter your date of expenses")
        
        expenses=[product,amount,typeofproduct,date]
        print("your expenses added successfully")
        totalspending+=amount

    elif(userwant=="b"):
        print(expenses)
    
    

    elif(userwant=="c"):
        
        
        
       
        print(totalspending)

    elif (userwant=="d"):
        totalamount=float(input("enter your total amount for expenses"))
        restamount=totalamount-totalspending
        print(restamount)
    else:
        print("exit,thanku for using have a nice day")
        time.sleep(1)
        print("BYE")
        break



