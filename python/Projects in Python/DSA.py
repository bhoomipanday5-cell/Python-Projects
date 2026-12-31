# # a=10
# # e=45
# # f=89
# # b=48.9
# # c="bhoomi"
# # d=True
# # print(id(a))
# # print(id(e))
# # print(id(f))
# element=int(input("enter your element"))
# my_array=[1,6,7,9]
# for a  in my_array:
#     if (a==element):
#         print(my_array(a))
#     else:
#         print("not found")
#         break
#binary search


# my_array=[1,10,7,9,5]
# my_array.sort()             #[1,5,7,9,10]
# print(my_array)
# target=int(input("enter your search"))
# start=0
# end=len(my_array)-1
# mid=int(start+(end-start)/2)
# def printnum(target):

    

#     if(target>my_array[mid]):#check 2nd half
#         start=mid+1  #[9,10]
#         mid=int(start+(end-start)/2 ) #[10]
#     elif(target<my_array[mid]):
#         end=mid-1
#         mid=int(start+(end-start)/2 )
#     else:
#         print("your search is following")
#         return target
my_array = [1,2,3,4,5,6,7,8,9,10]
my_array.sort()  # [1, 5, 7, 9, 10]


target = int(input("enter your search: "))

