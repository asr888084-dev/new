# # p=[5,10,12,8]
# # for a in p:
# #     print(a)
# # print("comlete")

# txt=input("enter a word :")
# for p in txt:
#     print(p)

# for a in range (1,10,2):
#     print(a)

# for a in range (10,1,-2):
#     print(a)

# for i in range(1,11):
#     print(1,'x',i,'=',1*i)
# for i in range(10,-1,-1):
#     print(i)
# print("blast off")
for i in range (1,n+1):
 num=int(input("enter a no :"))
if i==1:
        gt=lt=num
elif num>gt:
        gt=num
elif num<lt:
        lt=num
print("greatest no",gt,"\nleat no,lt")