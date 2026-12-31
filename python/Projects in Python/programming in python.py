#conditional statement
#if statement
# age =int(input("enter your age "))
# if (age>=18):
#     print(" applicable for voting") 
# elif(15<=age<=18):
#     print(" not applicable for voting , wait some time ")
# else:
#     print("she or he is a child not applicable for voting wait many many years ")
# numb=int(input("enter your number"))
# if (numb>0):
#     print(" your number is positive")
# elif(numb<0):
#     print("your number is negative")
# else:
#     print("your num list in python
# name="bhoomi"
# print(name)
# name="lovey"
# print(name)
# name[2]="b"
# print(name)
# print(name[1:3])
# m="6777889jhj"
# print(max(m))
# print(min(m))
# print("helllo world")
# print("bhoomipanday")
# print("saumya dii bahut achi hai")
#using a function
# def greet():
#     print("bhoomi panday")
# greet()
# greet()
# def welcome_message():
#     print("welcome to this python programming")
# welcome_message()
# inspire()
# inspire()

# def inspire(name):
#     print("a discipline human's every day same and a nondiscipline human's every day is not same but every year is same ok ",name)
# inspire("bhoomi")
# inspire("ishaan dhawan sir")
# def square_num(a):
#     return a*a
   
# result=square_num(5)
# print(result)
def func(name="ishaandhawan"):
    vowels="aeiou"
    countvowel=0
    countconsonant=0
    for eachcharacter in name:
        if(eachcharacter .isalpha()):
            if (eachcharacter in vowels):
                countvowel+=1
                
            else:
                countconsonant+=1
               
    
        else:
           return "error you should write alphabets"
            
    return countvowel,countconsonant
   
   
result=func("jeetsaxenap")
print(result)
# x=10
# def func():
#     print("jeet")
# result=func()
# print(result)
# a="bhoomi"
# print(a)