# s = "Bhoomi"
# width = 2

# for i in range(0, len(s), width):
#     print(s[i : i + width])

# x = int(input("ENTER X"))
# y = int(input("ENTER Y"))
# z = int(input("ENTER Z"))
# n = int(input("ENTER N"))
# list_number=[]
# for i in range(0,x+1):
#     for j in range(0,y+1):
#         for k in range(0,z+1):
#             if (not(i+j+k==n)):
#                 a=[i,j,k]
#                 list_number.append(a)
            
                
# print(list_number)
# n = int(input())
# s = set()

# for i in range(1, n + 1):
#     a = int(input())
#     s.add(a)

# lst = list(s)
# lst.sort()

# print(lst[len(lst) - 2])  # ✅ यहाँ -1 की जगह -2 करना है
    # n=int(input("enter yiur n"))
    # data=[]
    # student=[]
    # scorel=[]
    # namel=[]
    # for i in range(1,n+1):
    #     name = input()
    #     score = float(input())
    #     scorel.append(score)
    #     namel.append(name)
    #     data.append(name)
    #     data.append(score)
    # student.append(data)
    # scores=set(scorel)
    # stol=list(scores)
    # stol.sort()
    # result=[]
    # for j in range(0,2*n):
    #     if stol[1]==data[j]:
    #         result.append(data[j-1])
    # result.sort()
    # print(result)
# student={}
# n=int(input("enter your number of students"))
# for i in range(1,n+1):
#     name, *line = input().split()
#     marks = list(map(float, line))
#     student[name]=marks
# query_name=input("enter your query name")
# for j in student:

#     if (query_name==j):
#         list_marks=student[j]
#         k=0
#         b=0
#         for k in range(0,3):
#             a=list_marks[k]
#             k+=1
           
#             b+=a
#         print((f"{b/3:.2f}"))
# 
N=int(input())
X=int(input())
shop={}
rate=0
for i in range(1,N+1):
    size=int(input())
    price = float(input())
    shop[size]=price
    rate+=price
print("total is rs",rate)
    
                    

     
        
    