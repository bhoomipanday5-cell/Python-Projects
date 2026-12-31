#open file
# file=open("mast.txt","r")
# data =file.read()
# print(data)
# file= open("mast.txt", "r") 
# # data= file.read() 
# print( file.read()) 
# # import os
# # print("पाइथन इस फोल्डर में ढूंढ रहा है:", os.getcwd())

# # # आपका पुराना कोड
# file = open("mast.txt", "r") 
import shutil
shutil.copycopy ("intri.txt","bhoomi.py")
with open("intro.txt","r") as file:
    data= file.readlines(3)
    print(data)
# data =data.lower()
# if ("jeet saxena" in data):
#     print("hit the file")
# else:
#     print("don't know")
# file=open("bhoomi.py","x")
# print(file.write("bhooomi panday"))
# # file.close()
# file.write("i have to do ")
file.read(4)